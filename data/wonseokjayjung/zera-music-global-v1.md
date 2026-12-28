# WonseokJayJung/ZERA-Music-Global-v1

## Resumen

ZERA Music Global v1 es una flota de adaptadores LoKr (LyCORIS) para síntesis de música a partir de texto, construida sobre el modelo base ACE-Step 1.5 Turbo y publicado por CONNECT AI LAB bajo el identificador WonseokJayJung en Hugging Face. No es un modelo completo, sino un conjunto de siete cartuchos de adaptación de entre 1,83 MB y 3,54 MB (unos 14 MB en total) que modifican módulos de atención concretos del backbone para especializarlo en cinco géneros globales: cine negro orquestal, K-pop de Seúl, lo-fi de Tokio, latin afrobeats y trailer sinfónico.

El objetivo es ofrecer generación musical local a 48 kHz en estéreo con aceleración nativa en Apple Silicon mediante MLX, sin telemetría en la nube. Los adaptadores son extremadamente ligeros (270 336 o 540 672 parámetros entrenables, alrededor del 0,01 %–0,02 % del total) y se activan mediante etiquetas de disparo como `zera_sound`, `zera_seoul`, `zera_tokyo`, `zera_latin` o `zera_epic`.

Su relevancia radica en dos hallazgos técnicos: la dominancia causal de los módulos `v_proj` y `o_proj` en la atribución de timbre del DiT de flow matching de ACE-Step, y una fusión aditiva de Kronecker en cero-shot que permite combinar dos cartuchos para generar géneros híbridos sin reentrenamiento. La licencia es propietaria (ZERA SF-1.1), no abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoKr (LyCORIS) sobre backbone ACE-Step 1.5 Turbo, DiT de flow matching |
| Parametros totales | 270 336 (VO-only) o 540 672 (QKVO) por cartucho entrenable; backbone no disponible |
| Parametros activos | No es MoE; entrenable 0,01 %–0,02 % del backbone |
| Longitud de contexto | No disponible (modelo de generación de audio, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano, inglés, japonés y español |
| Licencia | ZERA SF-1.1 (propietaria, con uso comercial limitado); backbone ACE-Step 1.5 con licencia MIT |
| Formato de pesos | Adaptadores LoKr en formato MLX/LyCORIS; repo de 0,0 GB |

## Arquitectura y entrenamiento

El modelo base es ACE-Step 1.5 Turbo, un DiT (Diffusion Transformer) de flow matching para generación de audio de 48 kHz en estéreo. Sobre él se entrenan adaptadores LoKr que actúan sobre las proyecciones de atención: la variante completa toca `q_proj`, `k_proj`, `v_proj` y `o_proj` (540 672 parámetros), mientras que la variante VO-only modifica únicamente `v_proj` y `o_proj` (270 336 parámetros). El perfilado de sensibilidad por gradiente mostró que 16 de 16 de los módulos más sensibles son `v_proj` u `o_proj`, con `decoder.layers.0.self_attn.v_proj` a la cabeza (0,573).

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Sí se documentan dos innovaciones: la ablación causal controlada a igualdad de parámetros que demuestra que VO-only supera a QK-only (y en el caso de TokyoLoFi también a la variante QKVO completa), y la fusión sonora Kronecker aditiva exacta `W = W_0 + 0,45 ΔW_A + 0,45 ΔW_B` mediante `lycoris_net.merge_to()`, que mezcla dos cartuchos entrenados sin pasos adicionales de entrenamiento.

## Capacidades

- Generación de música a partir de texto (text-to-music) a 48 kHz en estéreo.
- Especialización en cinco géneros globales mediante etiquetas de disparo: cine negro, K-pop/K-indie de Seúl, lo-fi y city-pop de Tokio, latin afrobeats con guitarra española y trailer sinfónico híbrido.
- Multilingüismo en las indicaciones de texto: coreano, inglés, japonés y español.
- Fusión en cero-shot de dos géneros mediante combinación Kronecker de adaptadores.
- Ejecución local con aceleración MLX en Apple Silicon; velocidad de hasta 9,0× tiempo real (RTF entre 0,111 y 0,184).
- Ejecución gratuita en Google Colab con GPU T4 mediante un cuaderno publicado por el autor.
- Privacidad por diseño: 0 bytes de telemetría en la nube.
- No se documentan capacidades de tool calling, agentes, visión ni audio a texto.

## Casos de uso

- Producción musical de género cinematográfico: cargar el cartucho `noir_brut` con la etiqueta `zera_sound` para generar pistas de cine negro con un coseno de marca de 0,9931 sobre datos no vistos, adecuado para bandas sonoras de cortometrajes y tráilers.
- Música para publicidad y marcas locales: `latin_pulse` con `zera_latin` reduce el error de centroide espectral un 42,0 % (de 284,3 a 164,9 Hz), útil para piezas de afrobeats latinos con guitarra española dirigidas a mercados hispanohablantes.
- Generación de K-pop y K-indie para creadores de contenido: `seoul_pop` con `zera_seoul` reduce el error de centroide un 73,8 % (de 1253,5 a 327,8 Hz), pensado para producción musical independiente en coreano e inglés.
- Lo-fi japonés para streaming y estudio: `tokyo_lofi_vo` con `zera_tokyo` obtiene un coseno de marca de 0,9871 y un error de centroide de 600,4 Hz, por encima incluso de la variante QKVO completa, adecuado para fondos musicales de city-pop o jazz-hop.
- Fusión de géneros híbridos: combinar dos cartuchos mediante `lycoris_net.merge_to()` genera mezclas como jazz-fusión de Seúl y Madrid o trailer sinfónico épico sin entrenamiento adicional, útil para departamentos de música que exploran sonoridades crossover.
- Prototipado en portátiles sin GPU dedicada: la aceleración MLX en Apple Silicon con un factor de hasta 9× tiempo real permite iterar composiciones en MacBook, y el cuaderno de Colab con T4 ofrece el mismo flujo en equipos sin hardware local.
- Investigación en adaptación paramétrica eficiente: los cartuchos VO-only de 1,83 MB sirven de banco de pruebas reproducible para estudiar cómo los módulos de atención condicionan el timbre en DiT de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales tipo MMLU o HumanEval (no aplican a un modelo de generación musical). Los datos cuantitativos disponibles son métricas internas del autor:

| Cartucho | Tamaño | Coseno de marca vs base | Error de centroide (Hz) | Notas |
|---|---:|---:|---:|---|
| `noir_brut` | 3,54 MB | 0,9931 (base 0,9826) | No disponible | Supera a LoRA de 42 MB (0,9880) |
| `noir_vo_lokr` | 1,83 MB | +0,0116 vs QK-only | −201 Hz vs QK-only | Centroide de 547,6 Hz |
| `seoul_pop` | 1,83 MB | No disponible | −73,8 % (1253,5 → 327,8) | KO + EN |
| `tokyo_lofi_vo` | 1,83 MB | 0,9871 (QKVO 0,9825) | 600,4 (QKVO 681,0) | Supera a QKVO completa |
| `tokyo_lofi` | 1,83 MB | 0,9825 | −50,1 % | Variante QKVO |
| `latin_pulse` | 1,83 MB | No disponible | −42,0 % (284,3 → 164,9) | ES |
| `orchestral_epic` | 1,83 MB | 0,9906 (base 0,9864) | No disponible | Trailer sinfónico |

Rendimiento en inferencia declarado: RTF entre 0,111 y 0,184 en Apple Silicon (hasta 9,0× tiempo real).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser adaptadores sobre un backbone DiT de generación musical de audio, los pesos completos del backbone no se documentan en esta información.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el autor cita Apple Silicon con MLX y GPU T4 de Google Colab.
- Compatibilidad con GPU de consumo: sí, en Apple Silicon (chip con aceleración MLX) y en GPU T4 vía Colab; no se confirma compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: librería `mlx` en Apple Silicon y cuaderno Jupyter en Google Colab; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,111 a 0,184, equivalente a hasta 9,0× tiempo real; no se aportan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros adaptador | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| ZERA Music Global v1 | LoKr sobre ACE-Step 1.5 | 270 336–540 672 por cartucho | ZERA SF-1.1 (propietaria) | Hugging Face | 7 cartuchos, 5 géneros, KO/EN/JA/ES |
| LoRA estándar sobre ACE-Step 1.5 (del propio autor) | LoRA | 11,01 M (42,05 MB) | Según backbone MIT | Referencia interna | Inferior en coseno de marca (0,9880 frente a 0,9931) |
| ACE-Step 1.5 Turbo (base) | DiT de flow matching | Backbone completo, no disponible | MIT | Público | Coseno de marca base de 0,9826–0,9864 |

No se dispone de datos de otros modelos comparables de text-to-music de 48 kHz en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: ZERA SF-1.1 solo permite uso comercial a fundadores individuales o pequeñas empresas con ingresos anuales inferiores a 1 000 millones de KRW (aproximadamente 1 millón de USD) y un máximo de 5 puestos; para empresas mayores se requiere licencia aparte.
- El backbone ACE-Step 1.5 es MIT, pero los adaptadores y su combinación están sujetos a la licencia propietaria del autor.
- Los cartuchos están especializados en cinco géneros concretos; se desconoce su comportamiento fuera de esas etiquetas de disparo.
- No se publican datos de entrenamiento (tokens, composición del dataset, sesgos) ni evaluaciones independientes, por lo que el riesgo de sesgo y de alucinación sonora (artefactos, repeticiones) no es cuantificable.
- El número de descargas registrado es 0 y la fecha de publicación es reciente (25 de diciembre de 2026), por lo que no existe validación amplia de la comunidad.
- El tamaño del repositorio es de 0,0 GB, lo que sugiere una publicación muy reciente o incompleta; conviene verificar la integridad de los archivos antes de designar el modelo para producción.
- Los datos de rendimiento provienen únicamente del autor; no hay replicación independiente de las métricas de coseno de marca ni del RTF.
- Ejecución limitada a Apple Silicon (MLX) y Google Colab en la documentación; no se describe ruta de despliegue en servidores NVIDIA con vLLM u equivalentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-Music-Global-v1
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Step/Ace-Step1.5
- Cuaderno de Google Colab: https://colab.research.google.com/gist/wonseokjung/90c914ab71113c9466a4ac894ed45e53/ZERA_Music_Global_Colab.ipynb
- Sitio del proyecto: https://www.ezerai.xyz
- Paper V en Zenodo (DOI): https://doi.org/10.5281/zenodo.25626591
- DOI de concepto: 10.5281/zenodo.25626590
- Licencia: archivo LICENSE en el repositorio del modelo
