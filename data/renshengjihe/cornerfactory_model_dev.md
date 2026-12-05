# renshengjihe/cornerfactory_model_dev

## Resumen

Corner Factory models es un archivo de investigación publicado por el usuario renshengjihe en Hugging Face, orientado a generación de vídeo para conducción autónoma. No se trata de un modelo único, sino de una colección de 8 checkpoints (6 pesos principales en safetensors y 2 adaptadores en formato PyTorch) que se organizan según una jerarquía de herencia explícita a partir de un modelo base común denominado NeoVerse, que no se distribuye en este repositorio.

El repositorio ocupa 55,2 GB y contiene 36.859.850.454 bytes de pesos según la model card. Cada uno de los seis checkpoints principales pesa 6.098462 GB, lo que sugiere una arquitectura de tamaño homogéneo reutilizada en distintas etapas de entrenamiento (resolución 336p y 720p, datos frontales RGB o mixtos, distintos epochs y steps). Los adaptadores NFT26 y NFT53 son ficheros de 0,134538 GB cada uno.

La relevancia es acotada: se trata de un artefacto de investigación sin pipeline declarado, sin licencia especificada, sin descargas ni likes, y con documentación exclusivamente en chino. Está pensado para reproducir o continuar el entrenamiento de la familia NeoVerse/NeoObj/NeoPose/NeoRig/NeoEmb, no para uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de generación de vídeo; probablemente difusión o transformer de vídeo, sin confirmar) |
| Parametros totales | no disponible (peso por checkpoint: 6,098462 GB en safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors y adaptadores .pt) |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints principales) y .pt (adaptadores) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. La organización por herencia (NeoVerse como base, del que derivan NeoObj, NeoPose, NeoRig y NeoEmb) y el uso de resoluciones 336p y 720p apuntan a un modelo generativo de vídeo condicionado, probablemente con etapas separadas para objeto, pose, rig y embedding. Los checkpoints se nombran por epoch o step de entrenamiento (epoch147, epoch23, step2869, epoch56-iter63, epoch11, SFT1000), lo que indica fases de preentrenamiento y ajuste supervisado (SFT1000) seguidas de adaptadores NFT26 y NFT53.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card aclara que no se empaquetan dependencias base, datos ni entorno, y que los checkpoints originales se conservan tal cual. Los adaptadores NFT26 y NFT53 se aplican sobre SFT1000; NFT26 es solo un prerrequisito de entrenamiento y no se carga de forma acumulativa con NFT53 en inferencia.

## Capacidades

- Generación de vídeo para escenarios de conducción autónoma (etiqueta autonomous-driving).
- Generación de vídeo en resoluciones 336p y 720p, con variantes de datos frontales RGB y mixtos.
- Módulos especializados por tarea: NeoObj (objeto), NeoPose (pose), NeoRig (rig) y NeoEmb (embedding).
- Ajuste fino mediante adaptadores (NFT26, NFT53) sobre el checkpoint SFT1000.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo chino declarado.
- Modo thinking, visión general, audio: no disponible.

## Casos de uso

- Investigación en generación de vídeo sintético para conducción autónoma: usar los checkpoints NeoObj y NeoPose para generar secuencias de vídeo de escenas de tráfico y aumentar datasets de entrenamiento de percepción.
- Aumento de datos para detectores y segmentadores: generar vídeo 720p con NeoObj (mixed_step2869) para cubrir clases poco representadas en el dataset original.
- Estudio de representaciones de pose y rig: emplear NeoPose y NeoRig para analizar cómo el modelo base codifica geometría y movimiento de actores en escena.
- Reproducción de experimentos: cargar SFT1000 junto con el adaptador NFT53 para replicar los resultados de la fase final de ajuste descritos en la jerarquía.
- Fine-tuning posterior: partir de NeoEmb SFT1000 y entrenar nuevos adaptadores sobre dominios específicos (por ejemplo, condiciones meteorológicas o ciudades concretas).
- Análisis comparativo de etapas de entrenamiento: comparar las salidas de los checkpoints 336p epoch147 y 720p epoch23 para estudiar el efecto de la resolución y del número de epochs en la calidad del vídeo generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; cada checkpoint principal pesa 6,098462 GB en safetensors, por lo que en fp16 se necesitan al menos unos 12 GB solo para pesos, más memoria para activaciones y decodificación de vídeo.
- GPU recomendadas: no disponible. Por el tamaño de pesos, una RTX 4090 (24 GB) podría alojar un checkpoint en fp16 con margen limitado; para 720p con lotes mayores se recomienda A100 o H100.
- ¿Cabe en GPU consumer? Probablemente sí un único checkpoint en una GPU de 24 GB, aunque sin datos oficiales de consumo de activaciones.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo de vídeo, el despliegue requeriría un pipeline propio de difusión o generación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables documentados en la información proporcionada, y la falta de arquitectura, licencia y benchmarks impide una comparación rigurosa con alternativas de generación de vídeo para conducción autónoma.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribución.
- Documentación exclusivamente en chino y muy escueta; sin arquitectura, dataset ni hiperparámetros.
- Sin pipeline declarado en Hugging Face, lo que dificulta la carga automática con transformers o diffusers.
- El modelo base NeoVerse no se distribuye, por lo que los checkpoints no son autónomos sin la dependencia original.
- Riesgo de alucinación visual y de artefactos en la generación de vídeo, especialmente en 720p y en escenas complejas.
- Idiomas soportados limitados al chino según la etiqueta, aunque al ser un modelo de vídeo el impacto del idioma es indirecto.
- Sin descargas ni validación comunitaria: no hay evidencia de reproducibilidad externa.
- Los adaptadores NFT26 y NFT53 no deben cargarse de forma acumulativa; hacerlo produciría resultados incorrectos.
- Fechas de creación y actualización (2026) posteriores a la fecha habitual de referencia: verificar la integridad y procedencia de los ficheros antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/renshengjihe/cornerfactory_model_dev
- Manifest de subida: https://huggingface.co/renshengjihe/cornerfactory_model_dev/blob/main/manifest.json
- Estado de subida: https://huggingface.co/renshengjihe/cornerfactory_model_dev/blob/main/UPLOAD_STATUS.json
