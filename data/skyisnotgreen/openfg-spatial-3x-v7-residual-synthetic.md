# SkyIsNotGreen/openfg-spatial-3x-v7-residual-synthetic

## Resumen

OpenFG Spatial 3x v7 residual synthetic es un modelo de superresolucion de imagen 3x desarrollado por el usuario SkyIsNotGreen dentro del proyecto OpenFG. No es un upscaler autonomo al uso: funciona como un refinador de residuo anclado a EASU (Edge-Adaptive Spatial Upsampling), una tecnica clasica de escalado de AMD FSR1. El modelo recibe un fotograma RGB de baja resolucion junto con una linea base EASU+RCAS4 previamente reducida a baja resolucion y predice un residuo con signo que se suma a la salida de EASU, con un limite inferior de -0,01 y recorte a [0, 1].

La caracteristica mas relevante es su orientacion al renderizado neuronal en videojuegos: el residuo solo se ejecuta sobre mosaicos (tiles) seleccionados por una puerta logistica de 31 caracteristicas, de modo que EASU sigue siendo la base a pantalla completa y el coste adicional se concentra donde aporta valor. El paquete se publica bajo licencia MIT con procedencia sintetica verificable, sin capturas de juegos ni activos externos, lo que lo hace atractivo para integracion comercial en motores y pipelines de reescalado en tiempo real.

La arquitectura es una red neuronal convolucional ligera (48 canales, 5 bloques, 6 canales de entrada y 27 de salida), distribuida en formato propietario `model.ofg` y como referencia ONNX. El repositorio ocupa 0,1 GB y se publica en diciembre de 2026 con runtime Vulkan disponible en la aplicacion companion del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera sobre EASU (formato propietario OFGNEUR1 v2, con exportacion ONNX de referencia); 6 canales de entrada, 48 canales, 5 bloques, 27 canales de salida |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT |
| Formato de pesos | `model.ofg` (OFGNEUR1 v2) y `model.onnx` + `model.onnx.data` |
| Escala | 3x |
| Entrada | RGB de baja resolucion + linea base EASU+RCAS4 reducida con box-downsample 3x3 |
| Salida | Residuo con signo, clamp min -0,01, aplicado como `clamp(easu + max(residual, -0.01), 0, 1)` |
| Puerta de seleccion | Logistica de 31 caracteristicas (`gate-synthetic-q0.json`, `min_score: 0.0`, `scale: 3`) |
| Tamano del repositorio | 0,1 GB |
| Runtime requerido | Soporte hibrido EASU+residuo para 3x, canales de salida `3*scale^2` y hasta 48 canales |

## Arquitectura y entrenamiento

El modelo es un refinador de residuo que se apoya en un pipeline de escalado hibrido. En lugar de reconstruir la imagen de alta resolucion desde cero, recibe dos entradas: el fotograma de baja resolucion (`low`) y una version reducida de la linea base EASU+RCAS4 (`easu_low`). Sobre esas seis canales (3 + 3) predice un residuo firmado que se suma a la salida de EASU, con un limite inferior de -0,01 para evitar artefactos negativos severos. La salida tiene 27 canales, coherente con `3*scale^2` para escala 3.

El entrenamiento se realizo exclusivamente con datos sinteticos: 56 familias de escenas procedurales divididas en 41 de entrenamiento, 7 de validacion y 8 de test reservado, con 7168 pares por escala a 1920x1080 (alta) y 640x360 (baja) para el factor 3x. Las escenas incorporan metodos de downsample variados y degradaciones sobre el fotograma de baja resolucion (desenfoque, ruido, compresion y degradaciones tipo TAA). No se usaron capturas de juegos ni activos externos, lo que garantiza la procedencia permisiva documentada en `provenance.json`. No se indica en la informacion disponible si hubo RLHF/DPO, decodificacion especulativa u otras innovaciones de entrenamiento; la innovacion principal es el esquema de residuo guiado por puerta sobre EASU.

## Capacidades

- Superresolucion de imagen 3x anclada a EASU+RCAS4, con prediccion de residuo firmado.
- Seleccion adaptativa por mosaicos mediante una puerta logistica de 31 caracteristicas (`min_score: 0.0`), que decide donde merece la pena ejecutar el residuo.
- Procesamiento imagen-a-imagen (pipeline `image-to-image`) orientado a renderizado neuronal de videojuegos.
- Compatibilidad con runtime Vulkan hibrido EASU+residuo para escalas 2/3/4 y hasta 64 canales.
- Exportacion ONNX de referencia para integracion en pipelines externos.
- Vector de test fijo incluido (`test-vector/`) para validacion determinista con tolerancia de 1 LSB.
- Procedencia sintetica verificable, apta para uso comercial bajo MIT.
- no disponible: capacidades de vision semantica, deteccion, segmentacion, texto o audio.

## Casos de uso

- Integracion en el companion scaler de OpenFG: el modelo se carga junto al pipeline EASU+RCAS4 existente y añade refinamiento de residuo solo sobre los mosaicos que la puerta logistica considera favorables, manteniendo el coste sobre la superficie de la pantalla. Es su uso principal y el soportado por el runtime Vulkan del proyecto.
- Renderizado neuronal en motores de videojuegos: al anclarse a EASU (base de FSR1) en lugar de partir de cero, el modelo puede insertarse en el camino de post-procesado de un motor sin reemplazar el pipeline temporal existente, con un coste adicional limitado al residuo.
- Reescalado de contenido procedimental en herramientas de autor: los datos de entrenamiento proceden de 56 familias de escenas procedurales, por lo que el modelo esta especialmente alineado con contenido generado (texturas, escenarios sinteticos, material de pruebas) antes de subirlo a 1080p.
- Validacion de pipelines de superresolucion: el paquete incluye un vector de test fijo (`input.npy`, `easu.npy`, `easu_low.npy`, `residual.npy`, `output.npy`, `expected.json`) que permite comprobar en integracion continua que la implementacion del runtime coincide con la referencia dentro de 1 LSB.
- Retrocompatibilidad de contenido a 360p en pantallas 1080p: el modelo fue entrenado con pares 640x360 -> 1920x1080, por lo que encaja en escenarios de reescalado de frames o videos de baja resolucion que necesitan reconstruccion 3x con fidelidad estructural.
- Despliegue en plataformas con Vulkan pero sin CUDA: al no depender de un framework de aprendizaje profundo y ofrecer un runtime Vulkan propio, el modelo puede ejecutarse en GPU de escritorio con soporte Vulkan (independientemente del fabricante) desde la aplicacion companion, sin necesidad de PyTorch ni CUDA.

## Benchmarks y rendimiento

Resultados sobre el test reservado de synthetic-v5 (8 familias de escenas, 7168 pares por escala):

| Metodo | PSNR | SSIM | LPIPS | DISTS | LPIPS vs EASU | DISTS vs EASU |
|---|---:|---:|---:|---:|---:|---:|
| EASU+RCAS4 | 27,206 | 0,8925 | 0,23437 | 0,11834 | +0,00% | +0,00% |
| v7 residual | 28,325 | 0,9195 | 0,14751 | 0,09497 | -37,06% | -19,75% |

El modelo mejora la linea base EASU+RCAS4 en las cuatro metricas: +1,119 dB de PSNR, +0,0270 de SSIM, -37,06% en LPIPS y -19,75% en DISTS. No se han publicado comparaciones contra otros modelos de superresolucion (Real-ESRGAN, SwinIR, HAT, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada (el peso del repositorio es de 0,1 GB, pero no se detalla el consumo en ejecucion).
- GPU recomendadas: no disponible. El runtime Vulkan de la aplicacion soporta escalas 2/3/4 y hasta 64 canales, con soporte hibrido EASU+residuo y coincidencia con el vector de test dentro de 1 LSB.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: runtime Vulkan de OpenFG (aplicacion companion); exportacion `model.onnx` + `model.onnx.data` como referencia para integracion en pipelines ONNX. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican: es un modelo de vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables dentro de la informacion proporcionada. La tabla siguiente resume lo que se conoce del modelo frente a la referencia interna (EASU+RCAS4) y deja el resto como no disponible.

| Modelo | Parametros | Contexto | Rendimiento (test reservado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFG Spatial 3x v7 residual synthetic | no disponible | no aplica | PSNR 28,325 / SSIM 0,9195 / LPIPS 0,14751 | MIT | Hugging Face y repositorio OpenFG |
| EASU+RCAS4 (linea base interna) | no aplica (algoritmo clasico) | no aplica | PSNR 27,206 / SSIM 0,8925 / LPIPS 0,23437 | MIT (por el proyecto) | OpenFG |
| Real-ESRGAN, SwinIR, HAT, etc. | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es un upscaler autonomo: requiere EASU como base a pantalla completa y una implementacion hibrida EASU+residuo, ademas de canal de salida `3*scale^2` y hasta 48 canales en el runtime.
- Entrenamiento exclusivamente sintetico: no se ha validado con capturas reales de juegos dentro del paquete (la validacion con GravityMark y fotogramas de juego permanece local). Puede existir una brecha de dominio frente a contenido real.
- Escala fija a 3x. Aunque el runtime soporta 2/3/4, este paquete concreto esta entrenado y empaquetado para 3x.
- Procedencia permisiva: el modelo esta alineado con contenido procedimental, no con material de terceros, por lo que no esta disenado para reconstruir contenido real de forma fidedigna.
- Sin informacion sobre sesgos, alucinacion (no aplica como tal, pero si riesgo de artefactos en texturas), cuantizacion o metricas de latencia.
- Licencia MIT, permite uso comercial, pero conviene verificar la documentacion del runtime y del contrato del modelo en el repositorio antes de integrarlo en produccion.
- Dependencia de la version del runtime: requiere una version que soporte el formato OFGNEUR1 v2 y el residuo sobre EASU con clamp minimo -0,01.
- El vector de test admite una tolerancia de 1 LSB; desviaciones mayores indicarian una implementacion incongruente con la referencia.

## Enlaces

- Hugging Face: https://huggingface.co/SkyIsNotGreen/openfg-spatial-3x-v7-residual-synthetic
- Repositorio fuente y documentacion del runtime: https://github.com/sky-is-green/openfg
- Contrato del modelo: https://github.com/sky-is-green/openfg/blob/main/docs/MODEL-CONTRACT.md
- Documentacion del escalador: https://github.com/sky-is-green/openfg/blob/main/docs/SCALER.md
