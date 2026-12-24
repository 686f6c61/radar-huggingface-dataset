# Xylolabs/openpilot-driving-Tenstorrent-Tensix

## Resumen
`Xylolabs/openpilot-driving-Tenstorrent-Tensix` es un repositorio de pesos y kernels que porta 29 checkpoints de conduccion de `commaai/openpilot` al formato nativo de los aceleradores Tenstorrent Tensix mediante la libreria TT-NN. Lo publica Xylolabs y el checkpoint raiz (`bf16x2/`) corresponde a "Scarab" (2026-12-14), con 169.372.317 bytes de pesos en precision bf16x2. El problema que resuelve es desplegar redes de conduccion autonomo de tamano contenido sobre hardware Blackhole sin depender de ONNX Runtime ni GPU.

La tecnica principal es el esquema `bf16x2`, que parte cada matriz de pesos en teselas BF16 de parte alta y residual, manteniendo los sesgos en FP32. El autor verifica paridad recurrente (2 semillas x 6 fotogramas) frente a ONNX Runtime FP32 en un chip Blackhole p300c, con PCC minimo de 0.999999648 en Scarab. En el interprete Python eager `bf16x2`, sin captura de traza, el rendimiento de Scarab es de 13.26 FPS (mediana 75.41 ms), limitado por el coste de despacho en host.

El repositorio es relevante para quien desarrolle sobre Tenstorrent porque agrupa 35 grafos desde la version `v0.8.0` hasta Scarab en un mismo paquete con licencia MIT, e incluye versiones divididas en `vision/bf16x2/` y `policy/bf16x2/` para releases antiguos. No se trata de un modelo de lenguaje general, sino de una coleccion de redes de deteccion y politica de conduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de conduccion de openpilot portadas a TT-NN (`bf16x2`, teselas BF16 alta + residual con sesgos FP32) |
| Parametros totales | no disponible (Scarab ocupa 169.372.317 bytes de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen/video por fotograma; sin contexto textual) |
| Tipos de cuantizacion | bf16x2 (BF16 emparejado alta/residual) con sesgos FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Tierra nativa TT-NN (`bf16x2`), sin safetensors ni GGUF |

## Arquitectura y entrenamiento
Cada grafo replica el comportamiento de los checkpoints de `commaai/openpilot`: un modulo de vision sobre la imagen de camara y un modulo de politica que produce el control de conduccion, con estados recurrentes entre fotogramas consecutivos. Las versiones mas recientes (Cheddar, Crumbly Cheddar, Scarab) presentan 169,3 MB de pesos; `v0.11.2` reduce a 154,5 MB y `v0.10.x` asciende a 222,6 MB. Algunos releases separan vision y politica en subcarpetas independientes.

El entrenamiento original corresponde a Comma.ai y no se documenta en la model card: no hay numero de tokens, composicion del dataset ni etapas de RLHF o DPO descritas. La aportacion de Xylolabs es la portabilidad a TT-NN: kernels e interprete `bf16x2` que dividen cada matriz en pares BF16 de parte alta y residual para aproximar la precision FP32 sin perder estabilidad en redes recurrentes. La validacion se hace con 2 semillas x 6 fotogramas frente a ONNX Runtime FP32, obteniendo PCC minimo superior a 0.9999996 en los checkpoints mas recientes.

## Capacidades
- Percepcion visual de la escena de conduccion a partir de imagenes de camara, mediante el modulo de vision.
- Generacion de senales de control (volante, acelerador, freno y estados recurrentes) mediante el modulo de politica.
- Ejecucion recurrente fotograma a fotograma, manteniendo estado entre pasos.
- Compatibilidad con 35 grafos de 29 checkpoints distintos, desde `v0.8.0` hasta Scarab.
- Carga en hardware Tenstorrent Tensix via TT-NN, con soporte para Blackhole p300c y TT-QuietBox 2.
- No dispone de generacion de texto, tool calling, capacidades de agente ni multilingues: es un modelo de vision-politica especifico de openpilot.

## Casos de uso
- Investigacion en conduccion autonomo sobre Tenstorrent: permite ejecutar checkpoints de openpilot en Blackhole para validar compensaciones de precision frente a FP32 sin depender de GPU.
- Comparativa de versiones de openpilot: los 29 checkpoints permiten medir regresiones o mejoras entre releases midiendo FPS, latencia mediana y PCC minimo con la misma infraestructura.
- Prototipado de hardware de bajo coste para vehiculo: el checkpoint `v0.11.2` (154,5 MB) reduce el pie de memoria y ofrece 18,03 FPS en Blackhole, adecuado para pruebas de concepto sobre TT-QuietBox.
- Validacion de paridad numerica: los scripts de paridad (2 semillas x 6 fotogramas) sirven de test base para cualquier port posterior de los grafos a nuevas arquitecturas o a trazas capturadas.
- Benchmark de despacho de TT-NN: al estar medido el interprete eager sin captura de traza, sirve para aislar costes de etapa host y estudiar cuellos de botella de despacho.
- Integracion en modelos de conduccion propios: los modulos de vision and policy separados (`<slug>/vision/bf16x2/` y `<slug>/policy/bf16x2/`) permiten sustituir solo el bloque de percepcion o de politica en un prototipo.

## Benchmarks y rendimiento

| Checkpoint | Fecha | Bytes de pesos | FPS en Blackhole | Mediana (ms) | PCC minimo |
|---|---|---:|---:|---:|---:|
| Scarab (raiz) | 2026-12-14 | 169.372.317 | 13,26 | 75,41 | 0,999999648 |
| Crumbly Cheddar | 2026-11-25 | 169.372.317 | 13,49 | 74,12 | 0,999999648 |
| Cheddar | 2026-11-17 | 169.372.701 | 13,46 | 74,28 | 0,999999954 |
| Mountain Dew (`v0.11.2`) | 2026-10-14 / 2026-10-23 | 154.465.061 | 18,03 | 55,46 | 0,999999999 |
| Rebellious Hope (`v0.10.x`) | 2026-07-27 | 222.611.101 | 12,08 | 82,79 | 0,999999997 |

Las mediciones corresponden al interprete Python eager `bf16x2` (un despacho TT-NN o mas por nodo ONNX, sin captura de traza), con batch 1, en un chip Blackhole p300c dentro de TT-QuietBox 2. FPS = 1000 / mediana en ms. El indice completo con 35 grafos, latencia, potencia y paridad esta en `BENCHMARKS.md`.

## Requisitos de hardware
- VRAM/DRAM: no es un modelo de GPU; se ejecuta sobre DRAM de Tenstorrent Tensix. El checkpoint mayor (222,6 MB de pesos) y el actual (169,3 MB) caben holgadamente en un chip Blackhole.
- Hardware valido: cualquier hardware Tenstorrent que TT-NN soporte para este interpreter; el autor reporta Blackhole p300c en TT-QuietBox 2. No hay datos publicados para Wormhole.
- No cabe ejecucion en GPU consumer (RTX, Apple Silicon) con este formato; no se publican GGUF ni safetensors para ello.
- Despliegue: TT-NN via `tt-metal` y el modelo zoo de Xylolabs; descarga con `hf download` filtrando `bf16x2/*`.
- Rendimiento observado: 12,08 a 18,03 FPS segun checkpoint (batch 1, interprete eager sin captura de traza); la latencia esta dominada por el despacho host.

## Comparativa con modelos similares

| Modelo | Formato/hardware | Tamano de pesos | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| openpilot-driving-Tenstorrent-Tensix (Scarab) | TT-NN `bf16x2`, Blackhole | 169,3 MB | 13,26 FPS, PCC 0,999999648 | MIT | Hugging Face y model zoo de Xylolabs |
| openpilot-driving-Tenstorrent-Tensix (Mountain Dew, v0.11.2) | TT-NN `bf16x2`, Blackhole | 154,5 MB | 18,03 FPS, PCC 0,999999999 | MIT | Mismo repositorio |
| commaai/openpilot (checkpoints originales) | ONNX/entrenamiento original, GPU/CPU | no disponible en esta ficha | Referencia FP32 usada para paridad; FPS no disponible | MIT (Comma.ai) | GitHub de commaai/openpilot |
| Otros portes de openpilot a aceleradores especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo de proposito general: no genera texto, no soporta tool calling ni razonamiento multi-paso; solo ejecuta la parte de vision y politica de openpilot.
- Los resultados FPS provienen de un interprete Python eager sin captura de traza; un despliegue optimizado con trazas podria mejorar, pero no puede esperarse latencia baja sin ese trabajo adicional.
- El parrafo de paridad mide coincidencia numerica con ONNX Runtime FP32, no calidad de conduccion. No se aportan metricas de seguridad, sesgo ni evaluacion en carretera.
- El entrenamiento y el dataset originales no se documentan en la ficha; identificacion de sesgos y riesgos de alucinacion no disponible en los datos.
- La disponibilidad de la libreria TT-NN y de drivers de Tenstorrent condiciona su despliegue; sin hardware Blackhole/Wormhole no hay ruta de ejecucion documentada.
- La licencia MIT se aplica al paquete de Xylolabs y a los modelos upstream de Comma.ai con aviso de copyright; no se indican restricciones adicionales para uso comercial.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a esa compania.
- Riesgo operativo evidente: el modelo genera controles de conduccion; cualquier uso en un vehiculo real queda fuera del alcance de estas garantias y requiere validacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driving-Tenstorrent-Tensix
- Guia del model zoo: https://modelzoo.xylolabs.com/m/openpilot-driving-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Openpilot upstream: https://github.com/commaai/openpilot
- Resultado de busqueda sin relacion: https://tentexplorer.com/what-is-car-camping-guide/ (contenido sobre acampada en coche, no relevante para la ficha)
