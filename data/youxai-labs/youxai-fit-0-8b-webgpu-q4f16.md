# YouxAI-Labs/youxai-fit-0.8b-webgpu-q4f16

## Resumen

YouxAI Fit 0.8B WebGPU es un modelo compacto de clasificación de texto (scoring de encaje laboral, "job-fit") desarrollado por YouxAI Labs, afinado a partir de Qwen/Qwen3.5-0.8B mediante LoRA y empaquetado en formato Q4F16 para ejecución nativa en navegador mediante WebGPU. Su propósito es puntuar la adecuación entre una oferta de empleo y un candidato en tres ejes numéricos (role fit, skills fit y seniority fit), sin generar texto, lo que permite inferencia totalmente local y privada en Chrome con cero peticiones de red una vez cacheados los pesos en OPFS.

El modelo es deliberadamente pequeño: el repo ocupa 0,3 GB y los pesos cuantizados pesan aproximadamente 255 MiB (267,41 MB de descarga antes del primer score). Emplea una arquitectura derivada de Qwen3.5 con atención de tipo gated deltanet, una LoRA de 16 capas fusionada y una cabeza ridge (regresión) en la capa 16, con decodificación cero: no produce tokens, sino puntuaciones numéricas. Esta decisión de diseño reduce la latencia a cientos de milisegundos por evaluación en hardware consumer (Apple M1, Chrome 158).

La relevancia actual del modelo reside en su enfoque "browser-native": demuestra que un scorer de calidad razonable (AUC compuesto 0,880 en su evaluación interna de 74 ítems) puede ejecutarse íntegramente en el cliente, sin GPU dedicada ni backend, lo que resulta atractivo para extensiones de navegador y herramientas de privacidad. No obstante, sus capacidades están acotadas estrictamente a la clasificación numérica de encaje laboral; no genera explicaciones ni texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 con gated deltanet, LoRA de 16 capas fusionada y cabeza ridge en capa 16 |
| Parametros totales | 69.747.584 (según safetensors); pesos cuantizados ~255 MiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompts de evaluación con media de 1.526 tokens; caché de prefijo de 422-496 tokens) |
| Tipos de cuantizacion | Q4F16 (RTN, round-to-nearest) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado WebGPU/WGSL, Q4F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y se afina mediante LoRA sobre 16 capas, fusionando posteriormente los adaptadores. Sobre la representación de la capa 16 se aplica una cabeza ridge (regresión lineal regularizada) que proyecta el estado oculto a tres ejes numéricos: role fit, skills fit y seniority fit. La inferencia es de "zero-decode": no hay generación autorregresiva de tokens, sino un único forward pass seguido de la cabeza de regresión. El motor de ejecución está implementado en WGSL para WebGPU y es de código abierto (Apache-2.0) en el repositorio youxai-webgpu.

Los datos de entrenamiento no están detallados en la información disponible (no se especifica número de tokens, composición del dataset ni si hubo RLHF/DPO). La model card menciona una evaluación held-out de 74 ofertas de empleo reales (54 pares puntuados) con hashes de la cabeza de score congelados antes de abrir el conjunto de evaluación, lo que sugiere un protocolo de validación controlado. La innovación técnica destacable es la ejecución nativa en navegador con caché de prefijo compartida de 4 slots (reutilizando 422,4 tokens de media) y precisión de prefill "hmul", que reduce la latencia en comparación con alternativas generativas.

## Capacidades

- Clasificación numérica de encaje laboral en tres ejes: role fit, skills fit y seniority fit.
- Scoring determinista: deriva de repetición de 0 puntos en 10 pares muestreados (gate G6).
- Ejecución local en navegador mediante WebGPU/WGSL, con pesos cacheados en OPFS y cero peticiones de red tras la primera carga.
- Caché de prefijo compartida de 4 slots para acelerar evaluaciones repetidas.
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso.
- No soporta agentes ni decodificación especulativa (no hay decodificación).
- Capacidades multilingües: no disponibles (no declaradas).
- No soporta visión, audio ni modo thinking.

## Casos de uso

- Extensión de navegador para matching de ofertas de empleo: el modelo puntúa en local cada oferta que el usuario visita, mostrando un indicador de encaje sin enviar datos a servidores, gracias a la caché en OPFS y a la inferencia WebGPU.
- Filtrado previo en portales de empleo: integrado en el cliente, descarta ofertas con score bajo antes de cualquier llamada al backend, reduciendo coste de servidor y latencia percibida.
- Herramientas de privacidad para candidatos: permite evaluar el encaje de un CV contra ofertas sin que el texto salga del dispositivo, cumpliendo requisitos de RGPD por diseño.
- Prototipado rápido de productos de reclutamiento: al ser Apache-2.0 y ejecutarse en Chrome, se puede integrar en demos y MVPs sin infraestructura GPU.
- Scoring por lotes en el navegador: con 659 ms por evaluación en M1 y caché de prefijo, se pueden puntuar decenas de ofertas en segundos dentro de una sesión.
- Comparación de seniority en pipelines de selección: el eje seniority fit (AUC 0,877) permite descartar candidatos con nivel inadecuado antes de la revisión humana.
- Evaluación offline en dispositivos sin conectividad: una vez cacheados los pesos, el scorer funciona sin red, útil en entornos restringidos.

## Benchmarks y rendimiento

Evaluación held-out de 74 ítems (54 pares puntuados, prompts de 1.526 tokens de media) en Apple M1 con Chrome 158 WebGPU:

| Modelo / scorer | Tamano descarga | Latencia media / job | Memoria GPU pico | AUC compuesto | AUC seniority | Brecha de separación (>= 15) | Gates |
|---|---:|---:|---:|---:|---:|---:|---|
| YouxAI Fit 0.8B (hmul, 16L LoRA + ridge L16) | 267,41 MB | 659,1 ms (611,7 ms cache hit) | 442,8 MB | 0,880 | 0,877 | 17,6 | 5/5 PASS |
| YouxAI Fit 0.8B (exact) | 267,41 MB | 684,9 ms | 442,8 MB | 0,880 | 0,880 | 17,6 | 5/5 PASS |
| Qwen3.5-0.8B stock congelado (hmul, sin LoRA) | 267,41 MB | 649,5 ms | 357,9 MB | 0,775 | 0,536 | 8,0 | Separation FAIL |
| Gemma 4 E2B legacy (motor WebGPU propio) | 2.008,43 MB | 3.889 ms | no disponible (2.428 MB footprint Chrome) | 0,807 | no disponible | no disponible | Reordering FAIL |
| Qwen3.5-2B Full JSON Decode | ~1.012 MB | 3.416 ms | 1.134 MB | 0,889 | 0,841 | 28,4 | 5/5 PASS |

Smoke test de API pública (4 prompts sintéticos, 204 tokens de media, M1 Chrome 158):

| Caso sintético | role / skills / seniority | Blend | Latencia | Deriva |
|---|---|---:|---:|---:|
| Strong Match (Senior Backend) | 82 / 69 / 61 | 75 | 142,5 ms | 0 |
| Wrong Seniority (VP, 15+ años) | 0 / 56 / 0 | 20 | 144,0 ms | 0 |
| Adjacent Stretch (Staff Frontend) | 0 / 22 / 29 | 11 | 116,1 ms | 0 |
| Wrong Domain (enfermera UCI) | 0 / 0 / 30 | 3 | 144,6 ms | 0 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 358 MB para la base y 443 MB de pico en memoria GPU en la evaluación (M1, Chrome 158).
- GPU recomendadas: Apple M1 o superior (Metal-3), GPUs integradas con soporte WebGPU; no requiere GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU con WebGPU habilitado; el límite es el soporte del navegador, no la VRAM.
- Opciones de despliegue: motor propio youxai-webgpu (WGSL/WebGPU) en navegador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 659,1 ms por job en M1 (611,7 ms con cache hit, 929,6 ms sin caché); 136,8 ms de media en prompts cortos de 204 tokens con caché de prefijo; deriva de repetición 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC compuesto | Licencia | Despliegue |
|---|---|---:|---:|---|---|
| YouxAI Fit 0.8B WebGPU | 69,7 M (pesos ~255 MiB) | no disponible | 0,880 | apache-2.0 | WebGPU navegador |
| Qwen3.5-0.8B stock (base congelada) | 0,8 B | no disponible | 0,775 | no disponible | WebGPU navegador |
| Qwen3.5-2B Full JSON Decode | 2 B | no disponible | 0,889 | no disponible | WebGPU navegador |
| Gemma 4 E2B legacy | no disponible | no disponible | 0,807 | no disponible | WebGPU navegador |

## Limitaciones y advertencias

- El modelo solo emite puntuaciones numéricas; no genera explicaciones ni texto. Para explicaciones se requiere un modelo generativo como YouXAI-Labs/Qwen3.5-2B-MTP-WebGPU.
- La brecha de separación pasa por solo 2,6 puntos sobre el umbral (17,6 frente a 15,0), lo que deja poco margen frente a variaciones de dominio.
- El rango de puntuación es de 50 (49 en la variante exact), inferior al 75 de Qwen3.5-2B, lo que indica menor granularidad en la escala.
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado para encaje laboral, puede heredar sesgos de los datos de ofertas y candidatos.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto), pero puede producir puntuaciones erróneas en ofertas fuera de dominio.
- Limitaciones de idioma: no se declaran idiomas soportados; la evaluación se realizó presumiblemente en inglés, sin confirmación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales no detalladas.
- Dependencia de WebGPU y Chrome: requiere un navegador con soporte WebGPU; la latencia y estabilidad pueden variar en otras plataformas.
- El modelo está diseñado para una extensión concreta (YouxAI v5.2.0) y su pipeline es text-classification, no generación; integrarlo fuera de ese contexto requiere adaptar la cabeza de score.

## Enlaces

- Hugging Face: https://huggingface.co/YouxAI-Labs/youxai-fit-0.8b-webgpu-q4f16
- Demo WebGPU: https://huggingface.co/spaces/Ar5en1c/YouxAI-WebGPU
- Motor WebGPU (Apache-2.0): https://github.com/Ar5en1c/youxai-webgpu
- Producto: https://youxai.app
- Manifiesto de integridad: https://huggingface.co/YouxAI-Labs/youxai-fit-0.8b-webgpu-q4f16/resolve/main/sha256-manifest.json
- Modelo generativo relacionado: https://huggingface.co/YouxAI-Labs/Qwen3.5-2B-MTP-WebGPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
