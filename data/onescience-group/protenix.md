# OneScience-Group/protenix

## Resumen

Protenix es un modelo de predicción de estructura de complejos biomoleculares, presentado por el grupo OneScience, que sigue la estela de AlphaFold 3. Predice la estructura tridimensional de complejos formados por proteínas, ácidos nucleicos, ligandos y otras moléculas a partir de entradas moleculares descritas en JSON y características MSA generadas localmente, produciendo archivos CIF con las coordenadas atómicas y puntuaciones de confianza en JSON.

Técnicamente combina una red de representación Pairformer con un Transformer de difusión a nivel atómico, lo que le permite abordar en un marco unificado tanto macromoléculas como ligandos pequeños. El paquete de Hugging Face está diseñado para su uso inmediato tras la descarga: incluye código, configuraciones, ejemplos, pesos preentrenados y scripts de validación, entrenamiento y ajuste fino.

Es relevante para el ámbito de la biología computacional porque ofrece una alternativa de código abierto con licencia Apache 2.0 a modelos propietarios de predicción estructural, con soporte tanto para GPU NVIDIA como para DCU de Hygon, y con un pipeline completo de preflight, inferencia, entrenamiento y fine-tuning reproducible localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer para representación + Transformer de difusión a nivel atómico |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos incluidos en el directorio `weights/` del paquete (formato concreto no especificado) |

## Arquitectura y entrenamiento

Protenix emplea una red de representación Pairformer combinada con un Transformer de difusión a nivel atómico. La predicción parte de una descripción molecular en JSON y de características MSA generadas localmente; el modelo produce coordenadas tridimensionales en formato CIF junto con puntuaciones de confianza. Esta combinación de representaciones de pares y difusión atómica es la misma familia de enfoques que AlphaFold 3, adaptada a un marco unificado para proteínas, ácidos nucleicos y ligandos.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio). El paquete incluye el dataset asociado `OneScience-Group/protenix_dataset` y un subconjunto de fine-tuning (`ft_datasets/finetune_subset.txt`). Se soporta entrenamiento en una sola GPU una vez provisto el dataset completo, y se documentan scripts de preflight, inferencia, entrenamiento y ajuste fino.

## Capacidades

- Predicción de estructura tridimensional de complejos biomoleculares (proteínas, ácidos nucleicos, ligandos y combinaciones).
- Generación de archivos CIF con coordenadas atómicas y puntuaciones de confianza en JSON.
- Procesamiento de entradas moleculares en formato JSON junto con características MSA locales.
- Ejecución de preflight checks estrictos sobre pesos, imports y dataset.
- Soporte de fine-tuning sobre subconjuntos de datos incluidos.
- Soporte de entrenamiento en una sola GPU con el dataset completo.
- Compatibilidad con GPU NVIDIA y DCU de Hygon (DTK 25.04.2 o superior).
- No dispone de tool calling, razonamiento multi-paso conversacional ni capacidades multimodales de texto: es un modelo especializado en estructura biomolecular.

## Casos de uso

- Predicción de estructura de complejos proteína-ligando: se introduce un JSON con la composición del complejo y las características MSA, y el modelo devuelve un CIF con la pose predicha y sus puntuaciones de confianza, útil en cribado virtual y diseño de fármacos.
- Predicción de estructuras de ácidos nucleicos y sus complejos: permite modelar interacciones proteína-ADN o proteína-ARN en un mismo marco, lo que simplifica flujos de biología estructural.
- Validación local del paquete completo: los directorios `configs/`, `models/`, `scripts/`, `examples/` y `weights/` permiten ejecutar `scripts/preflight.py` y verificar que el entorno, los pesos y los imports funcionan antes de lanzar inferencia a escala.
- Ajuste fino sobre dominios específicos: usando los pesos incluidos y `ft_datasets/finetune_subset.txt`, se puede adaptar el modelo a familias proteicas o tipos de ligando concretos con un pipeline reproducible.
- Entrenamiento desde cero o reentrenamiento: con el dataset completo `OneScience-Group/protenix_dataset` se puede lanzar entrenamiento en una sola GPU mediante `scripts/train_demo.sh`.
- Integración en entornos de desarrollo AI4S: el paquete está preparado para ejecutarse de forma automatizada en OneCode, lo que facilita prototipado y validación rápida en la nube.
- Despliegue en clústeres con aceleradores Hygon DCU: al soportar DTK 25.04.2 o superior, encaja en infraestructuras no basadas en NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU o DCU recomendados; la CPU solo se aconseja para comprobaciones básicas de conectividad y ejecución lenta.
- Para DCU de Hygon es necesario instalar DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible (la model card no especifica modelos concretos).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución local mediante el paquete de Hugging Face con `onescience[bio]`, scripts `preflight.py`, `inference_unified_demo.sh`, `train_demo.sh` y `finetune_demo.sh`; también ejecución automatizada en OneCode.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Protenix | no disponible | no aplica | Apache 2.0 | Hugging Face (OneScience-Group) | Pairformer + difusión atómica; soporte GPU y DCU |
| AlphaFold 3 | no disponible | no aplica | no disponible | no disponible | Referencia conceptual citada en la model card |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de estructura molecular, los sesgos se manifestarían como errores sistemáticos en ciertas familias proteicas o tipos de ligando.
- Riesgo de alucinación estructural: las predicciones pueden presentar alta confianza en regiones mal resueltas; es imprescindible revisar las puntuaciones de confianza antes de usar la estructura en producción.
- La calidad depende de las características MSA generadas localmente; una MSA pobre degrada la predicción.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni conversación multi-turno.
- Idiomas declarados limitados a inglés y chino; la documentación y scripts están en esos idiomas.
- Licencia Apache 2.0 permite uso académico y comercial, pero conviene revisar las licencias de las dependencias y del dataset asociado.
- El entrenamiento completo requiere el dataset `OneScience-Group/protenix_dataset`; sin él solo se dispone de inferencia y fine-tuning sobre el subconjunto incluido.
- El soporte para DCU requiere DTK 25.04.2 o superior; versiones anteriores pueden no funcionar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OneScience-Group/protenix
- Dataset asociado: https://huggingface.co/datasets/OneScience-Group/protenix_dataset
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Licencia Apache 2.0 del proyecto Protenix: https://github.com/bytedance/Protenix/blob/main/LICENSE
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
