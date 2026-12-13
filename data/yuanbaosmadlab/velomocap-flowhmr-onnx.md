# YuanBaoSMadLab/velomocap-flowhmr-onnx

## Resumen

FlowHMR es un modelo de captura de movimiento (motion capture) a partir de video, desarrollado por el equipo de FlowHMR y publicado originalmente en el repositorio `fafsaf1/flowhmr-0.46B`. Este repositorio concreto, `YuanBaoSMadLab/velomocap-flowhmr-onnx`, no contiene el modelo original sino una conversion a ONNX de un unico paso de flow-matching del modelo, empaquetada junto con sus pesos, para que el runtime VeloMocap pueda generar movimiento sin depender de PyTorch. La conversion la firman contribuidores de VeloMocap, no los autores originales.

El modelo subyacente es un MM-DiT (multi-modal diffusion transformer) de aproximadamente 0,46B parametros que emplea flow matching para producir movimiento fisicamente plausible a partir de video. La innovacion practica de este repositorio es que el grafo ONNX expone como entradas la tabla RoPE y las mascaras de atencion de banda estrecha, de modo que el bucle de integracion Euler de 20 pasos y la decodificacion permanecen en Rust dentro de VeloMocap. El resultado es un artefacto de inferencia ligero (3,9 MB de grafo) con los pesos en un sidecar de 1,7 GB.

Es relevante para desarrolladores que quieran integrar captura de movimiento en pipelines nativos sin arrastrar una dependencia de PyTorch, especialmente en despliegues embebidos o de escritorio. La licencia es estrictamente no comercial, lo que limita su uso a investigacion y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MM-DiT (multi-modal diffusion transformer) con flow matching |
| Parametros totales | ~0,46B (segun nombre del repo upstream) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (exportacion original); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision/movimiento, no linguistico) |
| Licencia | FlowHMR Model Weights License (no comercial) |
| Formato de pesos | ONNX (grafo `flowhmr_mmdit.onnx`) + sidecar `flowhmr_mmdit.weights.bin` |

## Arquitectura y entrenamiento

El modelo upstream es un MM-DiT que opera mediante flow matching, un paradigma generativo alternativo a la difusion clasica en el que se aprende un campo de velocidad que transporta ruido hacia la distribucion de movimiento. La exportacion a ONNX captura un unico paso de ese proceso; el bucle completo de 20 pasos Euler y la decodificacion se ejecutan fuera del grafo, en Rust, dentro de VeloMocap. Para permitir esa separacion, la tabla RoPE y las mascaras de atencion de banda estrecha se declaran como entradas del grafo en lugar de quedar embebidas.

No se ha reentrenado nada: la conversion es puramente de formato. Los pesos proceden de `flowhmr_latest.ckpt` del repositorio upstream `fafsaf1/flowhmr-0.46B`. La verificacion reportada por el autor de la conversion indica una diferencia absoluta maxima de 9,7e-3 frente a la referencia en PyTorch, con media de 2,1e-4 y ningun valor por encima de 1e-2, lo que sugiere una fidelidad numerica aceptable para fp32. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo RLHF o DPO, ya que la model card de este repositorio no lo detalla.

## Capacidades

- Captura de movimiento a partir de video: genera movimiento fisicamente plausible desde entrada visual.
- Inferencia sin PyTorch: el grafo ONNX se ejecuta con ONNX Runtime, lo que permite integrarlo en aplicaciones nativas.
- Control del bucle de integracion desde el host: los 20 pasos Euler y la decodificacion se gestionan en Rust, lo que facilita ajustar el numero de pasos o la estrategia de muestreo.
- Exportacion fp32 verificada numericamente contra la referencia PyTorch.
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes ni multilingues, dado que es un modelo de vision/movimiento.
- No se documenta modo thinking, vision adicional ni audio.

## Casos de uso

- Integracion en VeloMocap: colocar los dos ficheros en `models/flowhmr/` de una instalacion de VeloMocap permite generar movimiento sin instalar PyTorch, lo que simplifica el despliegue en entornos donde el stack de Python es indeseable.
- Herramientas de animacion en escritorio: un editor nativo puede cargar el grafo ONNX via ONNX Runtime y ejecutar el bucle Euler en su propio hilo, reduciendo la huella de dependencias frente a una integracion con PyTorch.
- Prototipado de pipelines de motion capture en Rust: al quedar el bucle de 20 pasos y la decodificacion en el host, es posible experimentar con el numero de pasos o con estrategias de muestreo sin reexportar el grafo.
- Investigacion en captura de movimiento: sirve como referencia de conversion ONNX fiel (diferencia maxima 9,7e-3) para comparar implementaciones o validar portes a otros runtimes.
- Despliegue en entornos embebidos o de borde: el grafo de 3,9 MB mas un sidecar de 1,7 GB es manejable en dispositivos con almacenamiento suficiente y permite inferencia local sin servicios externos.
- Evaluacion de modelos de flow matching para movimiento: util para equipos que quieran medir latencia y calidad de un MM-DiT de 0,46B en su propio hardware antes de comprometerse con el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de la conversion: diferencia absoluta maxima de 9,7e-3, media de 2,1e-4 y ningun valor por encima de 1e-2 frente a la referencia en PyTorch.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan aproximadamente 1,7 GB, por lo que se necesita al menos esa cantidad mas el espacio de activaciones del grafo; una estimacion conservadora seria 3-4 GB de VRAM para inferencia.
- GPU recomendadas: no se especifican en la model card. Por tamano, cabria en GPUs consumer con 8 GB o mas (RTX 3060, 4060, 4070) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 8 GB o mas, aunque no esta confirmado por el autor.
- Opciones de despliegue: ONNX Runtime es el runtime indicado; tambien podria ejecutarse con otros motores compatibles con ONNX, aunque no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de captura de movimiento ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: la FlowHMR Model Weights License prohibe el uso comercial de estos ficheros y de cualquier obra derivada.
- Es una conversion, no el modelo original: los autores de VeloMocap la publican sin garantia y sin respaldo de los autores upstream.
- Faltan ficheros auxiliares: `config.yml` y `motion_stats.json` no se incluyen en este repositorio; deben obtenerse del repositorio de codigo de FlowHMR (Apache-2.0).
- Solo se exporta un paso de flow matching: el bucle de 20 pasos Euler y la decodificacion deben implementarse en el host, lo que traslada complejidad al integrador.
- Fidelidad numerica acotada: aunque la diferencia maxima es 9,7e-3, no es una igualdad exacta con la referencia PyTorch; en aplicaciones sensibles podria requerir validacion adicional.
- Sin informacion sobre sesgos, alucinacion o limitaciones de contexto: la model card no los documenta.
- Sin datos de benchmarks ni de rendimiento: no es posible evaluar calidad de movimiento generado a partir de la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YuanBaoSMadLab/velomocap-flowhmr-onnx
- Modelo upstream: https://huggingface.co/fafsaf1/flowhmr-0.46B
- Codigo upstream (Apache-2.0): https://github.com/flowhmr/flowhmr
- Paper: arXiv:2610.03691, *FlowHMR: Physically Plausible Motion Capture from Video*
- Repositorio VeloMocap: https://github.com/YuanBaoSMadLab/velomocap
