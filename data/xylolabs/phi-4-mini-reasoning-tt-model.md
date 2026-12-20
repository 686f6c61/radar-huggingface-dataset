# Xylolabs/Phi-4-mini-reasoning-tt-model

## Resumen

Phi-4-mini-reasoning-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de razonamiento microsoft/Phi-4-mini-reasoning sobre aceleradores Tenstorrent Blackhole (perfil P150, un chip) mediante los componentes tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: los pesos son los de Phi-4-mini-reasoning, transformados y empaquetados en formato bfp4-packed (4,69 GB) para su carga en hardware Tensix.

El interés de esta ficha radica en que documenta una alternativa de inferencia fuera del ecosistema NVIDIA, con métricas de rendimiento publicadas para configuraciones de 1, 2 y 4 chips Blackhole en un QuietBox 2. El bundle incluye scripts y manifiesto bajo Apache-2.0, mientras que los pesos mantienen la licencia MIT del modelo base.

Al tratarse de un artefacto de despliegue y no de un modelo entrenado por Xylolabs, los detalles de arquitectura, datos de entrenamiento y benchmarks de calidad corresponden al modelo base de Microsoft y no se reproducen en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (corresponde al modelo base microsoft/Phi-4-mini-reasoning) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp4-packed (formato propietario para Tensix/Blackhole) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp4-packed (4,69 GB), cargados desde Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo ni su proceso de entrenamiento; esa información reside en la model card de microsoft/Phi-4-mini-reasoning. Lo que sí documenta es la pila de ejecución: tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos empaquetados en bfp4-packed y un servidor HTTP compatible con OpenAI. El primer arranque compila kernels TT-NN por longitud de prompt en un directorio .tt-cache, lo que introduce una latencia inicial dependiente del perfil de entrada.

El bundle se distribuye mediante tt-model-manager (tt-model pull/serve/check/stop) y requiere Linux x86_64, un chip Blackhole P150 y TT-KMD >= 2.11. El instalador aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario. No se documentan datos de entrenamiento, RLHF/DPO ni innovaciones algorítmicas propias más allá del pipeline de cuantización bfp4 y la compilación de kernels para Tensix.

## Capacidades

- Generación de texto con modo de razonamiento, heredado de Phi-4-mini-reasoning (etiquetas think en el modelo base).
- Soporte de tool calling: el quickstart incluye `tt-model check --tools`, lo que indica verificación de function calling en el servidor.
- Servidor HTTP compatible con OpenAI, integrable con clientes que hablen ese protocolo.
- Ejecución en aceleradores Tenstorrent Blackhole (P150, p300, p300c), con perfiles de 1, 2 y 4 chips.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: despliegue de Phi-4-mini-reasoning en un Blackhole P150 para entornos que ya disponen de QuietBox 2 o tarjetas Blackhole y quieren evitar GPU NVIDIA, usando `tt-model serve` y el servidor OpenAI-compatible.
- Integración en pipelines existentes basados en API OpenAI: al exponer un endpoint compatible, se puede sustituir un backend GPU por este bundle sin reescribir el cliente, siempre que se respete el límite de una petición concurrente.
- Pruebas de concepto de tool calling: el comando `tt-model check --tools` permite validar rápidamente si el modelo y el servidor responden correctamente a llamadas a funciones antes de integrarlo en un agente.
- Evaluación de rendimiento y eficiencia energética: las métricas publicadas (TTFT, tokens/s, vatios, J/tok) permiten comparar configuraciones de 1, 2 y 4 chips para decidir el dimensionamiento en producción.
- Investigación sobre cuantización bfp4: el bundle sirve como referencia reproducible para estudiar el impacto de bfp4-packed en calidad (KL divergence y answer-check accuracy se publican en el repositorio de pesos) frente a otras precisiones.
- Prototipado de asistentes de razonamiento de contexto corto: con 4.224 tokens de ventana, encaja en tareas de pregunta-respuesta técnica, resolución de problemas matemáticos breves o generación de código acotada, no en conversaciones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio sí publica métricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL 512, OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 87,1 | 5.876,4 | 117,64 | 77,2 | 0,653 | 1 chip bfp4-packed (sostenido: 118,11) |
| p300 | 512 | 128 | 1 | 187,4 | 2.732,2 | 123,62 | 130,7 | 0,736 | 2 chips bfp4-packed (sostenido: 177,48) |
| p300x2 | 512 | 128 | 1 | 99,4 | 5.148,9 | 135,20 | 209,9 | 1,242 | 4 chips bfp4-packed (sostenido: 169,07) |

Para métricas de calidad (KL divergence, answer-check accuracy) el autor remite al repositorio Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: perfil P150 (1 chip) como mínimo; también soportado en p300 (2 chips) y p300x2 (4 chips, QuietBox 2).
- Memoria: los pesos bfp4-packed ocupan 4,69 GB; el requisito exacto de memoria del dispositivo no se detalla, pero el despliegue está pensado para la memoria on-chip/DRAM de Blackhole.
- Sistema operativo: Linux x86_64.
- Software: TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager; el instalador aprovisiona SFPI 7.96.0 si falta.
- No es compatible con GPU NVIDIA ni con CUDA; no se documenta despliegue en llama.cpp, Ollama, vLLM estándar ni TGI (la etiqueta vllm aparece en los tags, pero el servidor descrito es el de tensix-runner).
- Limitación de concurrencia: `max_num_seqs = 1`, es decir, una sola petición simultánea.
- Latencia y throughput: según la tabla anterior, TTFT de 87,1 ms y 117,64 tok/s de generación en P150; 135,20 tok/s en p300x2.
- Primer arranque: compilación de kernels TT-NN por longitud de prompt en .tt-cache, con coste de tiempo inicial.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni de Phi-4-mini-reasoning en GPU, ni de otros bundles Tenstorrent). La comparación relevante sería frente al propio modelo base ejecutado en GPU, pero no hay cifras en el repositorio para hacerla.

| Modelo | Parametros | Contexto | Licencia | Hardware | Datos en la ficha |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-tt-model | No disponible | 4.224 | MIT | Blackhole P150/p300 | Si |
| microsoft/Phi-4-mini-reasoning | No disponible | No disponible | MIT | GPU (no especificado) | No disponible |
| Alternativas Tenstorrent | No disponible | No disponible | No disponible | Blackhole | No disponible |

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (`max_num_seqs = 1`): no apto para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- Ventana de contexto limitada a 4.224 tokens, inferior a la del modelo base en su configuración habitual; descarta casos de uso con prompts largos o conversaciones extensas.
- Primer arranque lento por compilación de kernels TT-NN por longitud de prompt; conviene precalentar con las longitudes esperadas en producción.
- Dependencia de hardware propietario Tenstorrent Blackhole y de versiones concretas de software (ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0); la portabilidad a otras plataformas es nula.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no se documentan en el repositorio; deben evaluarse a partir del modelo base microsoft/Phi-4-mini-reasoning.
- Licencia: pesos MIT (uso comercial permitido con atribución), scripts y manifiesto Apache-2.0. Verificar el cumplimiento de ambas al redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción nula y ausencia de validación comunitaria.
- Idiomas soportados no declarados: no asumir cobertura multilingüe sin verificar el modelo base.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-tt-model
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Recursos gráficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
