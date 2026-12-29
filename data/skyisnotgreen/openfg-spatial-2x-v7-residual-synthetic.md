# SkyIsNotGreen/openfg-spatial-2x-v7-residual-synthetic

## Resumen

OpenFG Spatial 2x v7 residual synthetic es un refinador residual de superresolución 2x anclado en EASU (Edge-Adaptive Spatial Upscaling) y una puerta (gate) portable por mosaicos para el escalador complementario OpenFG. Lo desarrolla SkyIsNotGreen y se publica con licencia MIT. La entrada es el fotograma RGB a baja resolución junto con una línea base EASU+RCAS4 reducida a la mitad mediante un box-filter 2x2; el modelo predice un residuo con signo que se suma a EASU con la fórmula `clamp(easu + max(residual, -0.01), 0, 1)`.

La motivación es práctica: EASU es el escalador clásico usado en filtros de videojuegos (por ejemplo, FSR 1), pero introduce artefactos y falta de detalle fino. En lugar de sustituirlo, OpenFG mantiene EASU como línea base a pantalla completa y aplica el residuo neuronal solo en los mosaicos seleccionados por una puerta logística de 31 características. El paquete incluye pesos en formato OFGNEUR1 v2 y una exportación ONNX de referencia (6 canales de entrada, 48 canales internos, 5 bloques, 12 canales de salida) más un vector de prueba sintético fijo.

Es relevante ahora por su enfoque de "residuo sobre EASU" con coste controlado y por su procedencia sintética y permisiva: no se usaron capturas de juegos ni activos externos, y la procedencia queda registrada en `provenance.json`. No es un modelo de propósito general, sino una pieza de un pipeline de escalado neural para renderizado en tiempo real sobre Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de refinado residual sobre EASU (formato OFGNEUR1 v2; ONNX de referencia). 6 canales de entrada, 48 canales, 5 bloques, 12 canales de salida |
| Parametros totales | No disponible (el repositorio indica un tamano de 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no gestiona texto) |
| Licencia | MIT |
| Formato de pesos | `model.ofg` (OFGNEUR1 v2) y `model.onnx` + `model.onnx.data`; gate en JSON |

## Arquitectura y entrenamiento

El modelo es un refinador residual convolucional que opera a escala 2: recibe 6 canales de entrada (RGB de baja resolución y la línea base EASU reducida con box-filter 2x2), usa 48 canales en 5 bloques y produce 12 canales de salida, es decir, `3 * scale^2` (4 píxeles por canal RGB). El residuo predicho se suma a EASU con un mínimo de -0.01 para evitar degradaciones fuertes. Un gate logístico de 31 características, empaquetado como JSON, decide en qué mosaicos se ejecuta el residuo; EASU permanece como línea base a pantalla completa.

El entrenamiento se realizó con datos puramente sintéticos: 56 familias de escenas procedurales (41 de entrenamiento, 7 de validación y 8 de test retenido), 7168 pares por escala a 1280x720 en alta y 640x360 en baja para 2x, con métodos de submuestreo variados y degradaciones de ruido, desenfoque, compresión y efectos tipo TAA en el fotograma de baja resolución. No se emplearon capturas de juego ni activos externos. La validación local con GravityMark y fotogramas de juego no forma parte del paquete. No se documenta el uso de RLHF, DPO ni técnicas de alineación, que no aplican a este tipo de modelo.

## Capacidades

- Superresolución 2x de fotogramas RGB en un pipeline de imagen a imagen.
- Refinado residual sobre EASU: predice un residuo con signo que corrige la salida de EASU.
- Gate espacial por mosaicos: selecciona qué mosaicos se procesan con el residuo neuronal.
- Integración en renderizado en tiempo real mediante un runtime Vulkan con soporte híbrido EASU+residual.
- Salida con 12 canales (`3*scale^2`), pensada para operar a escala 2.
- Ejecución portable: exportación ONNX estándar y formato propietario OFGNEUR1 v2.
- Procedencia sintética y permissiva verificable en `provenance.json`.
- No soporta texto, tool calling, agentes, visión general ni capacidades multilingües.

## Casos de uso

- Escalado dentro de un filtro de renderizado en tiempo real: el modelo se ejecuta solo en los mosaicos seleccionados por el gate, con EASU como línea base a pantalla completa, lo que reduce el coste frente a procesar todos los píxeles con la red.
- Integración en un motor de videojuegos vía Vulkan: el runtime de la aplicación admite escalas 2/3/4 y hasta 64 canales, y su ejecución híbrida dispersa coincide con el vector de prueba fijo del paquete dentro de 1 LSB.
- Reconstrucción de fotogramas de baja resolución con degradaciones habituales (ruido, desenfoque, compresión y efectos tipo TAA), escenario para el que el modelo se entrenó específicamente con datos sintéticos.
- Evaluación de I+D sobre superresolución: el paquete incluye un vector de prueba fijo (`input.npy`, `easu.npy`, `easu_low.npy`, `residual.npy`, `output.npy`, `expected.json`) que permite verificar la implementación frente al modelo de referencia ONNX.
- Prototipado en Python con ONNX Runtime: `model.onnx` y `model.onnx.data` se pueden cargar sin el runtime Vulkan para validar la salida del residuo antes de portar la integración.
- Estudio de estrategias de gateado eficiente: el gate logístico de 31 características y sus métricas asociadas (`gate-config.json`, `gate-synthetic-q0.metrics.json`) permiten analizar el equilibrio entre calidad y cómputo de los mosaicos híbridos.
- Empaquetado en aplicaciones con requisitos de licencia permisiva: la MIT y la procedencia solo sintética hacen viable su distribución conjunta con otros componentes del renderizador.

## Benchmarks y rendimiento

| Metodo | PSNR | SSIM | LPIPS | DISTS | LPIPS vs EASU | DISTS vs EASU |
|---|---:|---:|---:|---:|---:|---:|
| EASU+RCAS4 | 27.380 | 0.8942 | 0.18157 | 0.11158 | +0.00% | +0.00% |
| v7 residual | 28.575 | 0.9250 | 0.11066 | 0.08661 | -39.05% | -22.38% |
| v6 residual | 27.791 | 0.8946 | 0.15520 | 0.10755 | -14.52% | -3.61% |

Resultados sobre el test retenido de la suite sintética v5 (8 familias de escenas retenidas, 7168 pares por escala a 1280x720 en alta y 640x360 en baja).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación del paquete.
- GPU recomendadas: no disponibles; el modelo está orientado a ejecución en runtime Vulkan dentro de un renderizador en tiempo real.
- Cabe en GPU consumer: presumiblemente sí, dado el reducido tamaño de la red (48 canales, 5 bloques), pero no se publican medidas.
- Opciones de despliegue: runtime Vulkan de la aplicación OpenFG (soporte híbrido EASU+residual, escalas 2/3/4, hasta 64 canales) y ONNX Runtime como referencia.
- Latencia y throughput estimados: no disponibles; la validación con GravityMark y fotogramas de juego permanece junto al autor y no forma parte del paquete.

## Comparativa con modelos similares

| Modelo | Enfoque | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenFG Spatial 2x v7 residual synthetic | Residuo sobre EASU con gate por mosaicos | 2x | MIT | Paquete público en Hugging Face (0 descargas) |
| EASU+RCAS4 (línea base del propio paquete) | Filtro espacial clásico no neuronal | Variable | No disponible | Integrado en el runtime OpenFG |
| v6 residual (versión anterior del autor) | Residuo sobre EASU sin gate documentado | No disponible | MIT (según el paquete actual) | No disponible como paquete aparte |

No se dispone en la información proporcionada de otros modelos directamente comparables en este nicho (escalado neural de bajo coste anclado en filtros espaciales clásicos).

## Limitaciones y advertencias

- Rendimiento validado solo con datos sintéticos: 56 familias de escenas procedurales, sin capturas de juego ni activos externos; la generalización a escenas reales no está medida en el paquete.
- La validación con GravityMark y fotogramas de juego queda fuera del repositorio, por lo que no puede verificar de forma independiente.
- Requiere soporte híbrido EASU+residual en el runtime (escala 2, salida de `3*scale^2` y hasta 48 canales); fuera de ese entorno no hay ejecución documentada salvo la referencia ONNX.
- El residuo se aplica con un mínimo de -0.01; no se documentan análisis de artefactos extremos en escenas fuera de dominio.
- Repositorio sin descargas ni likes en el momento de la ficha (0 y 0): no existe comunidad ni uso en producción documentado.
- Licencia MIT permisiva, sin restricciones para uso comercial; aun así, la procedencia sintética debe revisarse en `provenance.json` antes de redistribuir.
- No es un modelo de texto: no dispone de capacidades lingüísticas, agentes ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/SkyIsNotGreen/openfg-spatial-2x-v7-residual-synthetic
- Código y documentación de runtime: https://github.com/sky-is-green/openfg
- Contrato del modelo: https://github.com/sky-is-green/openfg/blob/main/docs/MODEL-CONTRACT.md
- Documentación del escalador: https://github.com/sky-is-green/openfg/blob/main/docs/SCALER.md
- Model card incluida en el paquete: `model-card.md` (referenciada en el repositorio de Hugging Face)
