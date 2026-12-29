# SkyIsNotGreen/openfg-spatial-4x-v7-residual-synthetic

## Resumen

OpenFG Spatial 4x v7 residual synthetic es un refinador residual de superresolución 4x anclado en EASU, desarrollado por SkyIsNotGreen dentro del proyecto OpenFG. El modelo no sustituye al escalador clásico: toma el fotograma RGB de baja resolución junto con una referencia EASU+RCAS4 reducida a baja resolución mediante box-downsample 4x4 y predice un residuo con signo que se suma al resultado de EASU, con un clamp inferior de -0,01.

El objetivo es mejorar el escalado de contenido de videojuegos en tiempo real (neural rendering, upscaling con Vulkan) manteniendo EASU como base a pantalla completa y ejecutando la red solo en teselas híbridas seleccionadas por un gate logístico de 31 características. El paquete incluye el modelo en formato propietario OFGNEUR1 v2 (6 canales de entrada, 48 canales internos, 5 bloques, escala 4), un modelo ONNX de referencia y métricas de entrenamiento realizado exclusivamente con datos sintéticos procedentes de 56 familias de escenas procedurales.

Es relevante ahora porque ofrece una vía de mejora de calidad perceptiva (LPIPS -35,35 % y DISTS -15,63 % frente a EASU) con procedencia sintética y permisiva (MIT), sin capturas de juegos ni activos externos, lo que simplifica la distribución y la integración en pipelines de renderizado. El repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual neuronal (OFGNEUR1 v2) sobre EASU; 6 canales de entrada, 48 canales, 5 bloques, salida de 48 canales |
| Parametros totales | No disponible (el paquete no publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a imagen); entrada operativa 480x270 con salida 4x |
| Tipos de cuantizacion | No disponible; incluye un gate logístico cuantizado etiquetado como `q0` (`gate-synthetic-q0.json`), sin detalle de esquema de cuantización de la red |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.ofg` (OFGNEUR1 v2) y `model.onnx` + `model.onnx.data` (ONNX); vectores de prueba en `.npy` |

## Arquitectura y entrenamiento

El modelo es un refinador residual: recibe `low` (RGB de baja resolución) y `easu_low` (la salida EASU+RCAS4 reducida 4x con box-downsample) y produce `residual`, que se recombina como `clamp(easu + max(residual, -0.01), 0, 1)`. La red OFGNEUR1 v2 usa 6 canales de entrada, 48 canales ocultos, 5 bloques y 48 canales de salida, con escala 4. EASU sigue siendo la base a pantalla completa y el residuo solo se aplica en las teselas híbridas que selecciona el gate logístico de 31 características (`min_score: 0.0`, `scale: 4`).

El entrenamiento utiliza únicamente datos sintéticos procedentes de 56 familias de escenas procedurales (41 de entrenamiento, 7 de validación y 8 de test retenido), con 7168 pares por escala a 1920x1080 de alta resolución y 480x270 de baja resolución (4x). El conjunto incluye métodos de downsample variados y degradaciones de la trama baja como desenfoque, ruido, compresión y artefactos similares a TAA. No se emplean capturas de juegos ni activos externos; la validación local con GravityMark y fotogramas de juego se mantiene fuera del paquete. No se documentan en la información disponible detalles de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Superresolución 4x de fotogramas RGB con refinamiento residual anclado en EASU+RCAS4.
- Selección de teselas mediante un gate logístico de 31 características que decide dónde se aplica el residuo.
- Integración en renderizado en tiempo real con soporte Vulkan de escalas 2/3/4 y hasta 64 canales en el runtime de la aplicación.
- Inferencia portable mediante el modelo ONNX de referencia (`low`, `easu_low` -> `residual`).
- Consistencia numérica verificada: la ejecución híbrida dispersa del runtime Vulkan coincide con el vector de prueba fijo del paquete dentro de 1 LSB.
- No soporta tool calling, agentes, razonamiento multilingüe ni procesamiento de texto: es exclusivamente un modelo de imagen a imagen.

## Casos de uso

- Upscaling en tiempo real de videojuegos en Vulkan: EASU actúa como base a pantalla completa y la red solo se ejecuta en teselas seleccionadas por el gate, reduciendo el coste frente a aplicar la red a todo el fotograma.
- Integración en el escalador companion de OpenFG: el runtime de la aplicación ya soporta escalas 2/3/4 y hasta 64 canales, por lo que el modelo puede enchufarse sin cambiar la tubería.
- Reconstrucción de contenido renderizado a 480x270 hacia 1920x1080 en pipelines de captura o streaming con degradaciones similares a las del entrenamiento (blur, ruido, compresión, TAA).
- Validación de pipelines de superresolución mediante los vectores de prueba fijos (`input.npy`, `easu.npy`, `easu_low.npy`, `residual.npy`, `output.npy` y `expected.json`) antes de desplegar en producción.
- Prototipado de escalado neuronal con procedencia permisiva (MIT y datos exclusivamente sintéticos), útil en entornos donde no se pueden usar capturas de juegos ni activos con derechos restrictivos.
- Investigación en refinerías residuales sobre filtros clásicos: la combinación EASU + residuo con clamp inferior de -0,01 sirve como referencia reproducible para comparar alternativas de gate y arquitectura.

## Benchmarks y rendimiento

Resultados publicados en el test retenido de synthetic-v5 (8 familias de escenas retenidas):

| Metodo | PSNR | SSIM | LPIPS | DISTS | LPIPS vs EASU | DISTS vs EASU |
|---|---:|---:|---:|---:|---:|---:|
| EASU+RCAS4 | 25.867 | 0.8617 | 0.28300 | 0.13766 | +0.00% | +0.00% |
| v7 residual | 26.719 | 0.8869 | 0.18298 | 0.11615 | -35.35% | -15.63% |

No se han publicado resultados de benchmarks en la informacion disponible para métricas adicionales (por ejemplo, latencia, throughput o comparativas con otros modelos de superresolución).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el paquete; por la configuración (48 canales, 5 bloques, parches pequeños a 480x270 de entrada), el coste por tesela es bajo, pero no se publica una cifra de memoria.
- GPU recomendadas: no disponibles. El runtime de referencia es Vulkan (app-lane), con soporte de escalas 2/3/4 y hasta 64 canales.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tag `vulkan` y el diseño por teselas apuntan a GPUs con soporte Vulkan, pero no se especifican modelos concretos.
- Opciones de despliegue: runtime Vulkan del proyecto OpenFG y modelo ONNX de referencia (`model.onnx` + `model.onnx.data`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La coincidencia con el vector de prueba fijo se verifica con un margen de 1 LSB en la ejecución híbrida dispersa.

## Comparativa con modelos similares

| Modelo | Enfoque | Escala | Licencia | Datos de entrenamiento | Disponibilidad |
|---|---|---|---|---|---|
| OpenFG Spatial 4x v7 residual synthetic | Residual sobre EASU+RCAS4 con gate de teselas | 4x | MIT | Sintéticos (56 familias procedurales) | Hugging Face + GitHub OpenFG |
| EASU+RCAS4 (línea base del paquete) | Filtro clásico de AMD FidelityFX | Variable | No indicada en la información disponible | No aplica (no entrenado) | Incluido como referencia en las métricas del paquete |
| Otros modelos de superresolución de imagen | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con modelos de superresolución de terceros en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el rendimiento en capturas reales de juegos no está validado dentro del paquete (la validación local con GravityMark se mantiene fuera).
- El residuo tiene un clamp inferior de -0,01, lo que limita la corrección a la baja respecto a EASU.
- Requiere soporte híbrido EASU+residual para 4x con 48 canales en el runtime; no funciona como modelo independiente sin la referencia EASU.
- El gate logístico (`min_score: 0.0`) determina qué teselas reciben la red; un umbral mal ajustado puede dejar sin refinamiento zonas relevantes.
- No dispone de procesamiento de texto, visión semántica ni capacidades multilingües; su uso está acotado a imagen a imagen.
- Riesgo de artefactos en contenidos fuera de la distribución sintética de entrenamiento (por ejemplo, tipos de escena, patrones o degradaciones no representados).
- La licencia MIT es permisiva para uso comercial, pero el modelo depende de EASU+RCAS4 como base; conviene revisar las condiciones de los componentes clásicos del runtime.
- 0 descargas y 0 likes en el momento de la consulta: el paquete es reciente (creado y actualizado el 2026-12-29) y no cuenta aún con validación de la comunidad.
- No se publica el recuento de parámetros totales, la cuantización de la red ni datos de latencia, lo que dificulta dimensionar despliegues sin medir en el runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SkyIsNotGreen/openfg-spatial-4x-v7-residual-synthetic
- Model card: https://huggingface.co/SkyIsNotGreen/openfg-spatial-4x-v7-residual-synthetic/blob/main/model-card.md
- Código y documentación del runtime: https://github.com/sky-is-green/openfg
- Contrato del modelo: https://github.com/sky-is-green/openfg/blob/main/docs/MODEL-CONTRACT.md
- Documentación del escalador: https://github.com/sky-is-green/openfg/blob/main/docs/SCALER.md
