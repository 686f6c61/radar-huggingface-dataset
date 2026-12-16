# Tbs4y/HAT

## Resumen

HAT (Hybrid Attention Transformer) es un modelo de superresolucion de imagenes basado en transformer, desarrollado originalmente por XPixelGroup (Chen et al., CVPR 2023, con version extendida en arXiv:2309.05239). Este repositorio, publicado por el usuario Tbs4y, redistribuye los pesos oficiales del modelo en su variante x4 junto con conversiones a ONNX preparadas para ejecutarse en el navegador mediante ONNX Runtime Web.

El repositorio incluye tres variantes: HAT-S_SRx4 para superresolucion clasica x4 con entrada reducida por interpolacion bicubica, y dos modelos con GAN para superresolucion de imagenes del mundo real (Real_HAT_GAN_SRx4 y Real_HAT_GAN_sharper, este ultimo orientado a resultados mas nitidos). Las versiones ONNX aceptan entradas fijas de 64x64 pixeles RGB en float32 y producen salidas de 256x256, procesando imagenes mayores mediante teselado con solapamiento.

Su relevancia practica radica en que ofrece pesos verificados con hashes SHA-256 y conversiones ONNX listas para produccion web, con una diferencia maxima frente al modelo PyTorch original de 2e-6 (HAT-S) y 6e-5 (modelos GAN) en la escala 0-1. El tamano del repositorio es de 0,6 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (Hybrid Attention Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 64x64 en ONNX) |
| Tipos de cuantizacion | no disponible (pesos en float32; ONNX en float32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth) y ONNX (.onnx) |

## Arquitectura y entrenamiento

HAT es un transformer disenado para restauracion de imagenes que combina atencion por ventanas desplazadas (shifted-window attention) con un modulo de atencion por canal, lo que permite activar mas pixeles en el calculo de la atencion que los transformers de superresolucion previos. La version extendida (arXiv:2309.05239) generaliza la arquitectura a tareas de restauracion de imagenes mas alla de la superresolucion.

Los pesos originales se entrenaron sobre los conjuntos DF2K y OST, segun indica el repositorio de XPixelGroup. Las variantes GAN incorporan entrenamiento adversario para superresolucion de imagenes reales. Las conversiones ONNX se exportaron con PyTorch 2.15 (opset 17) a entrada fija de 64x64, con la mascara de atencion de ventana desplazada almacenada como constante, optimizacion basica de grafo con ONNX Runtime 1.32 y tablas de sesgo de posicion relativa compactadas. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Superresolucion de imagenes x4 (de 64x64 a 256x256 en las versiones ONNX).
- Superresolucion clasica con entrada bicubica (HAT-S_SRx4).
- Superresolucion de imagenes del mundo real con GAN (Real_HAT_GAN_SRx4 y Real_HAT_GAN_sharper).
- Procesamiento de imagenes mayores mediante teselado con solapamiento de 64x64 pixeles.
- Inferencia en navegador mediante ONNX Runtime Web.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Mejora de miniaturas en aplicaciones web: el modelo ONNX de 64x64 a 256x256 puede ejecutarse en el cliente con ONNX Runtime Web para ampliar miniaturas sin enviar imagenes al servidor.
- Restauracion de fotografias antiguas o de baja resolucion: las variantes Real_HAT_GAN estan entrenadas para imagenes reales degradadas, por lo que son adecuadas para digitalizacion de archivos fotograficos.
- Escalado de imagenes en pipelines de vision por computador: como paso previo a modelos de deteccion o segmentacion que requieren resoluciones mayores.
- Procesamiento por lotes en servidor con PyTorch: los pesos .pth originales permiten integrar el modelo en pipelines de Python con GPU para ampliar conjuntos de imagenes.
- Mejora de capturas de pantalla o documentos escaneados: la variante sharper produce resultados mas nitidos, util para texto en imagenes de baja resolucion.
- Aplicaciones de edicion de imagen en el navegador: el teselado con solapamiento permite ampliar imagenes de mayor tamano de forma incremental en el cliente.
- Superresolucion en dispositivos con recursos limitados: al no requerir GPU dedicada en la version ONNX, puede ejecutarse en portatiles o moviles mediante WebAssembly.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo reporta la fidelidad de la conversion ONNX frente al modelo PyTorch: diferencia maxima de 2e-6 para HAT-S y 6e-5 para los modelos GAN en la escala 0-1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,6 GB, por lo que la inferencia con los pesos .pth en float32 requiere del orden de 1-2 GB de VRAM, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible; al ser un modelo de tamano moderado, cualquier GPU con al menos 2 GB de VRAM deberia ser suficiente, pero no se especifica.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (GTX 1060 o superior), aunque no se confirma.
- Opciones de despliegue: ONNX Runtime Web (navegador), PyTorch (servidor), ONNX Runtime (servidor o cliente). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HAT (este repositorio) | no disponible | entrada 64x64 (ONNX) | no disponible | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| SwinIR | no disponible | no aplica | no disponible | Apache 2.0 | GitHub oficial |
| ESRGAN / Real-ESRGAN | no disponible | no aplica | no disponible | BSD-3 / Apache 2.0 | GitHub oficial |

No se dispone de datos de benchmarks en la informacion proporcionada para establecer una comparativa cuantitativa con SwinIR o Real-ESRGAN. La comparativa se limita a aspectos de licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- Los modelos GAN pueden sobrepasar ligeramente el rango 0-1 en la salida; es necesario aplicar un clamp.
- Las versiones ONNX tienen entrada fija de 64x64; las imagenes mayores requieren teselado con solapamiento, lo que puede introducir artefactos en las juntas.
- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en dominios especificos.
- Riesgo de alucinacion visual: los modelos GAN pueden generar texturas o detalles inexistentes en la imagen original.
- La licencia Apache 2.0 cubre los pesos y el codigo, pero los datos de entrenamiento (DF2K, OST) tienen sus propios terminos, lo que puede afectar a usos comerciales.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-16; no hay evidencia de validacion por parte de la comunidad.
- No se especifican los parametros totales del modelo ni los requisitos exactos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Tbs4y/HAT
- Repositorio original de HAT (XPixelGroup): https://github.com/XPixelGroup/HAT
- Paper CVPR 2023: arXiv:2309.05239 (https://arxiv.org/abs/2309.05239)
- Carpeta de pesos originales en Google Drive: `1HpmReFfoUqUbnAOQ7rvOeNU3uf_m69w0`
