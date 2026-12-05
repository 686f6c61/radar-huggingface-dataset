# Schwi-AI/Qwen-Image-2.1-MosaicMate-LoRA

## Resumen

Qwen-Image-2.1-MosaicMate-LoRA es un adaptador LoRA de bajo rango (rank 8) disenado para el modelo de difusion de edicion de imagen Qwen-Image 2.1, desarrollado por Qwen (Alibaba). El adaptador anade una capacidad concreta: eliminar superposiciones de mosaico semitransparente (hasta opacidad 0.9) de imagenes y reconstruir el detalle subyacente a partir de las pistas de textura y estructura que sobreviven bajo la capa semitransparente. Lo publica el usuario Schwi-AI bajo licencia qwen-research, heredada del modelo base.

El problema que resuelve es el de la restauracion inversa de un alpha-blend: el modelo base Qwen-Image 2.1 ya posee cierta capacidad de eliminar oclusiones por mosaico, pero tiende a rellenar las zonas ocultas mediante generacion guiada por priors. Este LoRA empuja al modelo a reconstruir el detalle real a partir de la informacion residual, mejorando la fidelidad en mosaicos de opacidad ligera a moderada.

Es relevante por su enfoque acotado y ligero: 52 pares de imagenes, 20 epocas, resolucion de 0.5 MP y un repo de 0.1 GB. No introduce estilos ni conceptos nuevos, sino que ajusta el comportamiento del modelo base en una tarea de edicion de imagen especifica. El adaptador se distribuye en formato diffusers y se usa en pipeline image-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Qwen-Image 2.1 |
| Parametros totales | no disponible (rank 8, alpha 8; el repo pesa 0.1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (heredada del modelo base Qwen-Image 2.1) |
| Formato de pesos | diffusers (libreria diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar sobre Qwen-Image 2.1, un modelo de difusion para edicion de imagen. Se entreno con el trainer Fizgig v8.9.93, preset "Qwen 2.1 Edit" (rank 8, LR adaptativo), modulos de la familia `qwen_image21`, alpha 8 y resolucion de 0.5 MP. El dataset consta de 52 pares de imagenes (original y version con mosaico) durante 20 epocas. No se entreno sobre partes del cuerpo, angulos de vision ni texturas especificas, y no inyecta un estilo ni conceptos nuevos: el objetivo es que el modelo reconstruya el detalle ocluido a partir de pistas de textura y estructura preservadas bajo la capa semitransparente, en lugar de depender principalmente de la adivinacion guiada por priors.

La innovacion tecnica es la tarea en si: restauracion inversa de un alpha-blend semitransparente. El autor indica que el modelo base ya tiene cierta capacidad de eliminar oclusiones por mosaico, y que este adaptador mejora la precision en mosaicos de opacidad hasta 0.9. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset mas alla de los 52 pares, ni sobre uso de RLHF/DPO (no aplica a un LoRA de difusion).

## Capacidades

- Edicion de imagen image-to-image: eliminacion de superposiciones de mosaico semitransparente (opacidad hasta 0.9) y reconstruccion del detalle subyacente.
- Restauracion guiada por textura y estructura: prioriza la informacion residual bajo la capa semitransparente frente a la generacion por priors.
- Generalizacion a distintas regiones, texturas, tamanos de celda y areas del mosaico, aunque el rendimiento varia segun la entrada.
- Sin trigger word: se activa con la instruccion textual "Remove the semi-transparent mosaic".
- Compatible con el pipeline image-to-image de diffusers y con el modelo base Qwen-Image 2.1 en sus variantes Base y Turbo (segun los ajustes recomendados).
- No introduce estilos ni conceptos nuevos; no esta especializado en partes del cuerpo, angulos ni texturas concretas.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision o audio: no aplica (es un adaptador de edicion de imagen).

## Casos de uso

- Restauracion de imagenes con mosaico semitransparente: recortar la region afectada, cargar el LoRA sobre Qwen-Image 2.1 y aplicar la instruccion "Remove the semi-transparent mosaic" con strength 1.0, CFG 1.0, sampler euler/simple y 10-20 pasos (Base) o 4-8 pasos (Turbo). Adecuado para mosaicos ligeros a moderados donde se conserva informacion residual.
- Preprocesado en pipelines de vision por computador: eliminar oclusiones semitransparentes antes de tareas de deteccion, segmentacion u OCR, mejorando la calidad de la entrada.
- Restauracion de material de archivo o escaneado: recuperar detalle en imagenes digitalizadas con capas de mosaico aplicadas por herramientas de anonimizacion o edicion.
- Edicion creativa y retoque: reconstruir zonas ocluidas en flujos de trabajo de image-to-image sin cambiar el estilo global de la imagen.
- Investigacion en restauracion inversa de alpha-blend: banco de pruebas para estudiar cuanto detalle puede recuperarse de una capa semitransparente frente a la generacion por priors.
- Flujos con recursos limitados: al ser un LoRA de 0.1 GB sobre un modelo base ya cargado, se puede anadir a un despliegue existente de Qwen-Image 2.1 sin duplicar el coste de inferencia del modelo completo.
- Comparacion base vs. LoRA en evaluacion de calidad: usar los ajustes recomendados para medir la mejora en fidelidad de restauracion respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla cualitativa de resultados (imagen con mosaico, original, salida del modelo base con su diff y salida con el LoRA con su diff) sobre ejemplos que no forman parte del entrenamiento, pero sin metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Qwen-Image 2.1 y de la resolucion de trabajo (el LoRA se entreno a 0.5 MP).
- GPU recomendadas: no disponible. Al ser un adaptador sobre un modelo de difusion de imagen, se requiere hardware capaz de ejecutar Qwen-Image 2.1; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: libreria diffusers (pipeline image-to-image), con el modelo base Qwen-Image 2.1 cargado y el LoRA anadido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de eliminacion de mosaico sobre modelos de difusion de imagen) con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No garantiza recuperacion pixel-exacta: las capas semitransparentes implican perdida de informacion y las regiones muy degradadas pueden no recuperarse fielmente.
- El resultado depende del modelo base, de la opacidad de la capa y de la imagen de entrada.
- Entrenado con solo 52 pares de imagenes y 20 epocas: cobertura limitada; el autor advierte que el rendimiento puede variar segun la entrada.
- Recomendado recortar la imagen a la region aproximada del mosaico para evitar degradar la calidad en otras zonas y ahorrar tiempo de proceso.
- Licencia qwen-research: el uso del modelo base y de este LoRA con el sigue esa licencia, con posibles restricciones para uso comercial. Revisar los terminos antes de produccion.
- Riesgo de alucinacion: al ser un modelo generativo, puede inventar detalle en zonas donde la informacion residual es insuficiente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles.
- Para restauracion pixel-perfect con retoques manuales, el autor remite a su herramienta dedicada MosaicMate.

## Enlaces

- Hugging Face: https://huggingface.co/Schwi-AI/Qwen-Image-2.1-MosaicMate-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Herramienta dedicada MosaicMate: https://github.com/Schwi-AI/MosaicMate
- Imagen de ejemplo (mermaid) original, CC BY 3.0: https://opengameart.org/content/q-style-cartoon-mermaid
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
