# waynegm/ZipModels

## Resumen

ZipModels es un repositorio de Hugging Face que recopila varios modelos de segmentación de fallas geológicas para datos sísmicos, empaquetados por el usuario waynegm. No se trata de un único modelo de lenguaje, sino de una colección de pesos y código de distintos autores (Yinmin Dou, TorchSeis y el baseline de CIG-Bench) orientados a la interpretación sísmica en exploración geofísica. El repositorio ocupa 0,6 GB y fue creado el 30 de agosto de 2026, con última actualización el 26 de diciembre de 2026.

La model card enumera seis modelos de segmentación de fallas: FaultCIGBench (baseline de CIG-Bench), FaultNet, FaultSEG3D, FaultSEG3DPlus, FaultSSL y FaultSegV3. La licencia global del repositorio es MIT, aunque cada submodelo mantiene su propia licencia (MIT o Apache 2.0 según el caso) en su carpeta `*_src`. El repositorio registra 0 descargas y 0 likes, y no declara pipeline, idiomas ni descripción técnica detallada de arquitecturas en la información disponible.

Es relevante para desarrolladores e investigadores en geociencia que necesiten un punto único de acceso a implementaciones reproducibles de segmentación de fallas sísmicas, comparando variantes supervisadas (FaultSeg3D, FaultNet, FaultSegV3) con enfoques auto-supervisados (FaultSSL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de segmentación de imágenes sísmicas; no se detalla en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (repositorio); Apache v2 para FaultNet y FaultSSL; MIT para FaultCIGBench, FaultSEG3D, FaultSEG3DPlus y FaultSegV3 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de cada modelo. Por el nombre y la descripción de las entradas, se trata de redes de segmentación semántica aplicadas a volúmenes sísmicos 3D, con implementaciones procedentes de TorchSeis (FaultSEG3D, FaultSEG3DPlus) y modelos de Yinmin Dou (FaultNet, FaultSSL, FaultSegV3), más un baseline de CIG-Bench (FaultCIGBench). Los detalles de capas, número de parámetros, datos de entrenamiento, número de tokens o volúmenes sísmicos, y si hubo entrenamiento auto-supervisado o aumentación de datos no están disponibles en la información proporcionada.

No se documentan innovaciones técnicas concretas (atención lineal, decodificación especulativa u otras) en la model card. Cada subcarpeta `*_src` contiene su propio README y licencia, que son la fuente indicada para obtener detalles de arquitectura y entrenamiento.

## Capacidades

- Segmentación de fallas geológicas en datos sísmicos 3D (volúmenes sísmicos).
- Inferencia sobre volúmenes sísmicos mediante implementaciones en PyTorch (TorchSeis).
- Variantes supervisadas: FaultSEG3D, FaultSEG3DPlus, FaultNet, FaultSegV3, FaultCIGBench.
- Variante auto-supervisada: FaultSSL.
- Baseline de referencia para el benchmark CIG-Bench (FaultCIGBench).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Interpretación sísmica en exploración petrolífera: aplicar FaultSEG3D o FaultSegV3 a volúmenes sísmicos 3D para obtener máscaras de fallas que ayuden a los intérpretes a identificar estructuras geológicas.
- Comparación de métodos de segmentación: usar el repositorio para evaluar de forma homogénea FaultNet, FaultSSL y las variantes TorchSeis sobre un mismo dataset sísmico.
- Reproducción de benchmarks: emplear FaultCIGBench como baseline de CIG-Bench para replicar resultados publicados y comparar con modelos propios.
- Investigación en aprendizaje auto-supervisado: utilizar FaultSSL como punto de partida para experimentos con datos sísmicos no etiquetados.
- Desarrollo de pipelines de procesamiento sísmico: integrar los modelos en flujos de trabajo en PyTorch para generar mapas de fallas a partir de volúmenes 3D.
- Docencia y formación en geociencia computacional: disponer de implementaciones de referencia con licencias permisivas (MIT/Apache 2.0) para prácticas y proyectos académicos.
- Prototipado de detección de fallas en nuevos levantamientos sísmicos: desplegar un modelo preentrenado y afinarlo con datos locales etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de los volúmenes sísmicos y de la arquitectura concreta de cada submodelo (no documentada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la información disponible; las implementaciones son en PyTorch (TorchSeis) según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| FaultCIGBench | Baseline CIG-Bench | MIT | En este repositorio | Baseline de referencia |
| FaultNet | Segmentación de fallas (Yinmin Dou) | Apache 2.0 | En este repositorio | Modelo de autor externo empaquetado |
| FaultSEG3D | Segmentación de fallas (TorchSeis) | MIT | En este repositorio | Implementación TorchSeis |
| FaultSEG3DPlus | Segmentación de fallas (TorchSeis) | MIT | En este repositorio | Variante Plus de TorchSeis |
| FaultSSL | Segmentación de fallas auto-supervisada (Yinmin Dou) | Apache 2.0 | En este repositorio | Enfoque auto-supervisado |
| FaultSegV3 | Segmentación de fallas (Yimin Dou) | MIT | En este repositorio | Tercera versión de FaultSeg |

No se dispone de datos de parámetros, contexto ni rendimiento de estos modelos en la información proporcionada, por lo que la comparativa se limita a licencia, disponibilidad y descripción.

## Limitaciones y advertencias

- El repositorio es una compilación de materiales de terceros con licencias individuales; es necesario revisar el LICENSE y README de cada carpeta `*_src` antes de usar cada modelo.
- La licencia MIT del repositorio aplica al código de soporte en `src` y `notebooks`, no necesariamente a los pesos de cada submodelo.
- No hay información sobre sesgos, dominios geológicos de entrenamiento ni generalización a otros entornos sísmicos.
- No se documentan métricas, benchmarks ni validaciones de rendimiento.
- No hay información sobre requisitos de hardware, formato de pesos ni proceso de conversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento activo más allá de la última actualización registrada.
- No es un modelo de lenguaje: no aplican consideraciones de alucinación textual, pero sí riesgos propios de segmentación (falsos positivos/negativos en fallas).
- No se especifican idiomas ni documentación en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/waynegm/ZipModels
- README de FaultCIGBench: https://huggingface.co/waynegm/ZipModels/blob/main/FaultCIGBench_src/README.md
- README de FaultNet: https://huggingface.co/waynegm/ZipModels/blob/main/FaultNet_src/README.md
- README de FaultSEG3D: https://huggingface.co/waynegm/ZipModels/blob/main/FaultSEG3D_src/README.md
- README de FaultSEG3DPlus: https://huggingface.co/waynegm/ZipModels/blob/main/FaultSEG3DPlus_src/README.md
- README de FaultSSL: https://huggingface.co/waynegm/ZipModels/blob/main/FaultSSL_src/README.md
- README de FaultSegV3: https://huggingface.co/waynegm/ZipModels/blob/main/FaultSegV3_src/README.md
