# wepiqx/SenseNova-Loop-9B-Preview-MERNIK-GGUF

## Resumen

SenseNova-Loop-9B-Preview-MERNIK-GGUF es una cuantización en formato GGUF del modelo base SenseNova-Loop-9B-Preview, publicada por el usuario wepiqx. El modelo original, desarrollado por SenseNova, emplea una arquitectura propietaria denominada `sensenova_loop`, que combina un decodificador en bucle (looped decoder) con enrutamiento residual mHC y 24 capas SSM (State Space Model) con compuertas recurrentes. Esta cuantización está pensada exclusivamente para ejecutarse en una bifurcación parcheada de llama.cpp, ya que las compilaciones estándar no reconocen la arquitectura.

La relevancia de esta ficha radica en dos factores. Primero, el modelo base es un transformer híbrido de aproximadamente 9.200 millones de parámetros con capacidades SSM, lo que lo sitúa en una categoría arquitectónica poco común dentro del ecosistema open source. Segundo, la cuantización introduce una innovación técnica concreta: el pinado explícito en F32 de las 48 compuertas SSM (`ssm_alpha` y `ssm_beta`), que en las recetas genéricas como Q4_K_M se cuantizan y provocan una degradación severa con bucles repetitivos. El autor documenta que, sin esta protección, el modelo se vuelve inutilizable.

El archivo recomendado ocupa 5.310 MiB con 4,84 bits por peso (BPW), e incluye la torre MTP pero no la torre de visión. Está pensado para desarrolladores que necesitan ejecutar el modelo en hardware de consumo con un runtime especializado, y su licencia Apache 2.0 facilita el uso comercial, aunque con las advertencias técnicas que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `sensenova_loop` (decodificador en bucle + enrutamiento residual mHC + 24 capas SSM) |
| Parametros totales | 9.200.240.000 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 1024`) |
| Tipos de cuantizacion | Mezcla Q4_K, Q5_K, Q6_K, Q8_0 y F32; 4,84 BPW; 5300 MiB objetivo |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repo | 5,6 GB |
| Tensores totales | 538 |
| Tensores en F32 | 328 (61% por conteo, 40,13 MiB) |
| Compuertas SSM en F32 | 48/48 (`ssm_alpha` y `ssm_beta`) |
| Torres incluidas | MTP sí; torre de visión no (solo texto) |
| Runtime recomendado | llama.cpp con soporte `sensenova_loop` (fork de wepiqx) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B-Preview emplea la arquitectura `sensenova_loop`, que el autor de la cuantización describe como un decodificador en bucle con enrutamiento residual mHC. La estructura incluye 24 capas SSM, cada una con compuertas `ssm_alpha.weight` y `ssm_beta.weight` de forma `[4096, 32]`, situadas en la ruta recurrente. Esta combinación de atención y componentes de espacio de estados sitúa al modelo en la familia de arquitecturas híbridas, aunque no se dispone de detalles sobre la proporción exacta entre capas de atención y capas SSM, ni sobre el número total de capas del decodificador.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo base incluye una torre de visión y una torre MTP (multi-token prediction), de las cuales solo la MTP se conserva en esta cuantización. La innovación técnica más destacable de esta ficha es el pinado en F32 de las compuertas SSM: llama.cpp no protege estas compuertas por defecto, y al cuantizarlas a Q4_K el modelo degenera en bucles repetitivos. El autor fuerza las 48 compuertas a F32 mediante reglas explícitas de tipo de tensor, con un coste adicional de solo ~20,6 MiB. La asignación por tensor se guió por Gnom v5, un predictor de daño por cuantización que distribuye el presupuesto de bytes de forma no uniforme.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados en la model card.
- Razonamiento multi-paso gracias a la torre MTP incluida, que permite predicción multi-token.
- Procesamiento de contexto mediante componentes SSM, adecuado para secuencias recurrentes.
- Soporte de conversación multi-turno (etiqueta `conversational` en los tags).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con APIs de inferencia.
- Capacidades de visión no disponibles en esta cuantización (torre de visión excluida).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta modo thinking ni etiquetas think en la información disponible.

## Casos de uso

- Asistente conversacional en inglés o chino: el modelo puede gestionar diálogos multi-turno gracias a su naturaleza conversacional y a la torre MTP, adecuado para chatbots de atención al cliente en entornos bilingües.
- Generación de texto en producción con hardware de consumo: al ocupar 5.310 MiB en GGUF, puede desplegarse en GPU de gama alta para consumidores o en CPU con Vulkan/Metal, lo que permite servir texto generado sin infraestructura de centro de datos.
- Procesamiento de secuencias largas con componentes SSM: las 24 capas SSM permiten modelar dependencias recurrentes, útil para resumen de documentos o análisis de logs en flujos donde la ventana de contexto sea suficiente.
- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas para estudiar el comportamiento de decodificadores en bucle con enrutamiento mHC y capas SSM en tareas de generación.
- Evaluación de técnicas de cuantización: el archivo permite comparar recetas genéricas (Q4_K_M) frente a la asignación guiada por Gnom v5 con pinado F32, útil para investigadores que estudien el impacto de la precisión en compuertas recurrentes.
- Despliegue en entornos Apple Silicon: con la compilación Metal documentada, puede ejecutarse en macOS para prototipado local de asistentes de texto sin depender de CUDA.
- Experimentación con MTP: la inclusión de la torre de predicción multi-token permite probar decodificación especulativa en el fork de llama.cpp, aunque no se documentan métricas de aceleración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ocupa 5.310 MiB (5,19 GiB); con overhead de contexto y runtime, se recomienda al menos 6-8 GB de VRAM para offload completo con `-ngl 99`.
- GPU recomendadas: NVIDIA con CUDA (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100), AMD/Intel con Vulkan, Apple Silicon con Metal.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM; en 6 GB puede requerir reducir `-ngl`.
- Opciones de despliegue: llama.cpp con el fork `wepiqx/llama.cpp-sensenova-loop` (commit `61ee5470fe3ad56f3153fb36fb4e88ba44ce83d5`); el fork upstream GuideboardLabs en `fad174e` funciona para generación normal pero no soporta MTP. Se requiere `LLAMA_BUILD_SERVER=ON` incluso para `llama-cli`.
- Backends soportados en la compilación: CUDA, Vulkan, CPU y Metal.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Muestreo recomendado por el autor: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.00`; se advierte explícitamente de no bajar la temperatura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Preview-MERNIK-GGUF | ~9,2 B | no disponible | Apache 2.0 | GGUF | Requiere fork de llama.cpp; SSM gates en F32 |
| SenseNova-Loop-9B-Preview (base) | ~9,2 B | no disponible | Apache 2.0 | safetensors | Incluye torre de visión y MTP; requiere runtime propio |
| Alternativas de ~9B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la información |

No se dispone de información sobre modelos comparables de la misma categoría arquitectónica (híbridos con SSM) en la documentación proporcionada. La comparativa con alternativas de ~9B en formato GGUF no puede completarse sin datos de benchmarks ni especificaciones de contexto.

## Limitaciones y advertencias

- El archivo no funciona con llama.cpp estándar: requiere el fork `wepiqx/llama.cpp-sensenova-loop`, y las compilaciones genéricas fallan con `unknown model architecture: 'sensenova_loop'`.
- No se debe re-cuantizar ni eliminar los pines F32 de las compuertas SSM: el autor advierte que hacerlo (por ejemplo, con Q4_K_M genérico) provoca bucles y degeneración del modelo.
- La torre de visión no está incluida: el modelo es solo texto en esta cuantización.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Longitud de contexto no documentada; el ejemplo de uso emplea `-c 1024`, lo que sugiere que contextos muy largos pueden no estar validados.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks ni evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork no oficial de llama.cpp añade riesgo de mantenimiento y compatibilidad futura.
- El muestreo debe respetar la temperatura alta recomendada (`--temp 1.0`); bajarla puede degradar la calidad según el autor.
- El modelo base es un preview, por lo que su estabilidad y soporte a largo plazo no están garantizados.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/wepiqx/SenseNova-Loop-9B-Preview-MERNIK-GGUF
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-Preview
- Fork de llama.cpp con soporte `sensenova_loop`: https://github.com/wepiqx/llama.cpp-sensenova-loop
- Predictor Gnom v5 (MERNIK): https://github.com/wepiqx/MERNIK/tree/main/gnom
- Fork upstream GuideboardLabs: no disponible como URL directa en la información proporcionada
