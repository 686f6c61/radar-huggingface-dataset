# warpstead/enhance-models

## Resumen

Warpstead enhance models es una coleccion de seis archivos ONNX (mas las partes del VAE asociadas) que el equipo de Warpstead ha convertido y empaquetado para su aplicacion de escritorio de edicion de imagen. No es un modelo unico ni un modelo de lenguaje: es un conjunto de modelos de vision de proposito especifico para superresolucion, eliminacion de artefactos JPEG, inpainting y eliminacion de objetos. La app descarga cada archivo la primera vez que se necesita, verifica su SHA-256 y lo ejecuta en local con ONNX Runtime, usando DirectML sobre la GPU cuando esta disponible.

Los modelos subyacentes son pesos oficiales de terceros reconvertidos a ONNX: FBCNN para la limpieza de artefactos de compresion, Real-ESRGAN x4plus y Real-ESRGAN general x4v3 (en tres intensidades de denoising) para escalado, SwinIR-M para un escalado mas fiel y el UNet de inpainting de Moebius junto al VAE de PixelHacker para la herramienta de pincel de borrado. El repositorio pesa 1,5 GB y esta pensado como fuente de artefactos binarios versionados por commit, no como un modelo entrenado por el autor.

Su relevancia practica esta en el empaquetado: conversiones ONNX listas para ejecucion en Windows con DirectML, con reescritura de nodos en el UNet de Moebius (Einsum a MatMul y formas de entrada fijas) para acelerar la inferencia sin alterar el resultado numerico. La licencia es mixta, con componentes Apache-2.0, BSD-3-Clause y MIT segun el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (FBCNN, Real-ESRGAN), transformer (SwinIR-M), UNet + VAE (Moebius) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX; realesrgan-x4plus en fp32) |
| Idiomas soportados | no aplica (entrada y salida de imagen) |
| Licencia | mixta: Apache-2.0, BSD-3-Clause y MIT segun el archivo |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrupa modelos con arquitecturas distintas, cada uno orientado a una tarea. FBCNN es una red convolucional para eliminacion de artefactos JPEG con control de calidad ajustable. Real-ESRGAN x4plus y general x4v3 son redes de superresolucion basadas en ESRGAN con factor de escala x4; las tres variantes `realesr-general` mezclan los dos pesos oficiales en una intensidad de denoising fija (dn0, dn50, dn100). SwinIR-M es un transformer de ventana deslizante para restauracion de imagen, en su variante clasica x4 con entrada fija de 64x64 pixeles. Moebius es un UNet de inpainting que trabaja junto a un VAE (encoder y decoder) tomado de PixelHacker.

No se dispone de informacion sobre el entrenamiento original de estos modelos en la documentacion proporcionada: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO (no aplica en modelos de vision de este tipo). La innovacion tecnica documentada es de ingenieria de despliegue: las conversiones a ONNX son obra de los desarrolladores de Warpstead, y en el UNet de Moebius se reescribieron los nodos de cross-attention Einsum como MatMul y se fijaron las formas de entrada para que DirectML lo ejecute con rapidez, manteniendo los mismos numeros. Los archivos de Moebius parten del export ONNX de Simon Willison (`simonw/Moebius-ONNX`).

## Capacidades

- Superresolucion de imagen con factor x4 (Real-ESRGAN x4plus y general x4v3, SwinIR-M x4).
- Eliminacion de artefactos de compresion JPEG (FBCNN, variante color).
- Reduccion de ruido con tres intensidades seleccionables en la rama de escalado rapido (dn0, dn50, dn100).
- Inpainting y eliminacion de objetos mediante pincel (UNet de Moebius con VAE de PixelHacker).
- Ejecucion local en el PC del usuario: ninguna imagen sale del equipo.
- Aceleracion por GPU mediante DirectML en Windows; fallback a CPU con ONNX Runtime.
- Verificacion de integridad por SHA-256 de cada archivo descargado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Restauracion de fotos antiguas o escaneadas: aplicar Real-ESRGAN x4plus para cuadruplicar la resolucion y recuperar detalle en caras y texturas, con la ventaja de que el proceso ocurre en local y no expone imagenes privadas.
- Limpieza de imagenes comprimidas: FBCNN elimina el ringing y los bloques de compresion JPEG antes de un reescalado, lo que evita amplificar artefactos al usar despues un modelo de superresolucion.
- Eliminacion de objetos no deseados en fotografia: el pincel de borrado con Moebius permite quitar personas, cables o marcas de agua de una imagen y rellenar el hueco de forma coherente, integrado en el flujo de la app de escritorio.
- Preparacion de material grafico para impresion o publicacion: la rama "Faithful" con SwinIR-M ofrece un escalado mas conservador sobre recortes de 64x64, util cuando se prioriza fidelidad frente a creatividad del modelo.
- Procesado por lotes en un equipo de sobremesa: al ejecutarse con ONNX Runtime sobre DirectML, se puede automatizar el escalado de catalogos de imagenes en una GPU consumer sin depender de servicios en la nube.
- Reduccion de ruido previa a analisis de imagen: las variantes dn50 y dn100 de Real-ESRGAN general sirven como paso de denoising controlado antes de tareas de vision por computador o de OCR.
- Integracion en aplicaciones de terceros: los archivos ONNX pueden cargarse directamente con ONNX Runtime en otros proyectos, siempre que se respeten las licencias de cada componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los modelos (repo de 1,5 GB con varios archivos) y el uso de entrada fija de 64x64 en SwinIR-M, el consumo es moderado para una GPU de escritorio, pero no se aportan cifras.
- GPU recomendadas: no disponible. El diseno apunta a GPUs de PC con soporte DirectML en Windows.
- Cabe en GPU consumer: si, el objetivo declarado es ejecucion en la tarjeta grafica del PC del usuario mediante DirectML; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime con DirectML (Windows) o CPU; los archivos ONNX son compatibles con otros runtimes ONNX, aunque las optimizaciones estan pensadas para DirectML.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warpstead enhance models | Coleccion ONNX (FBCNN, Real-ESRGAN, SwinIR, Moebius) | x4 y fija 64x64 | ONNX | Mixta Apache-2.0/BSD-3-Clause/MIT | Hugging Face, 0 descargas |
| Real-ESRGAN (xinntao) | Superresolucion | x4 | PyTorch, ONNX no oficial | BSD-3-Clause | GitHub y pesos oficiales |
| SwinIR (JingyunLiang) | Restauracion con transformer | x4 | PyTorch | Apache-2.0 | GitHub y pesos oficiales |
| Moebius / PixelHacker (hustvl) | Inpainting | no aplica | PyTorch, ONNX via simonw | Apache-2.0 / MIT | Hugging Face |

La diferencia principal frente a los originales es el empaquetado ONNX optimizado para DirectML y la verificacion por hash, no una mejora de calidad. Para quien ya use PyTorch, los repositorios oficiales ofrecen mas variantes y control; para despliegue en Windows sin Python, este repositorio simplifica la integracion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- La licencia es mixta y cada archivo tiene la suya; es obligatorio revisar `LICENSE` antes de redistribuir o usar comercialmente un componente concreto.
- Las variantes `realesr-general` son mezclas de pesos oficiales creadas por Warpstead, no pesos oficiales publicados por el autor original.
- SwinIR-M tiene entrada fija de 64x64, lo que limita su uso directo a recortes de ese tamano y requiere troceado para imagenes mayores.
- El UNet de Moebius esta reescrito para DirectML; su comportamiento en otros runtimes ONNX no esta garantizado.
- Riesgo de artefactos y alucinacion visual: los modelos de superresolucion e inpainting pueden inventar detalle inexistente, especialmente en caras y texto.
- No se documentan sesgos, composicion del dataset ni evaluaciones de calidad en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Warpstead fija cada descarga a un commit concreto; cambiar de version requiere actualizar la referencia y verificar el nuevo hash.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/warpstead/enhance-models
- Sitio de Warpstead: https://warpstead.com
- FBCNN: https://github.com/jiaxi-jiang/FBCNN
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- SwinIR: https://github.com/JingyunLiang/SwinIR
- Moebius: https://github.com/hustvl/Moebius
- PixelHacker (VAE): https://huggingface.co/hustvl/PixelHacker
- Export ONNX de Moebius por Simon Willison: https://huggingface.co/simonw/Moebius-ONNX
