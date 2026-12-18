# PeptoneLtd/PepTron

## Resumen

PepTron es un modelo generativo de secuencia a ensamble (mediante flow matching) desarrollado por Peptone Ltd. que representa ensambles conformacionales de proteinas con cualquier nivel de desorden, desde dominios plegados hasta regiones intrinsecamente desordenadas. A diferencia de predictores de estructura estatica como AlphaFold, PepTron genera conjuntos de conformaciones, lo que resulta relevante para proteinas sin estructura unica.

El modelo se entrena sobre el PDB aumentado con ensambles sinteticos de regiones desordenadas generadas con IDP-o. Se distribuyen dos checkpoints: PepTron-base (preentrenado en el PDB) y PepTron (ajustado sobre IDRome-o, el proteoma humano desordenado sintetico), recomendado por el autor para mejor rendimiento en el proteoma completo.

La relevancia actual radica en cubrir el continuo orden-desorden en la prediccion de ensambles, un area donde los modelos estaticos fallan. El repositorio ocupa 30,9 GB y contiene checkpoints NeMo de aproximadamente 15 GB cada uno, cargados mediante el codigo propio del proyecto y no por `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de secuencia a ensamble basado en flow matching (detalles internos de red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de biologia computacional, entrada basada en secuencias de aminoacidos) |
| Licencia | CC BY 4.0 (pesos); Apache 2.0 (codigo en GitHub) |
| Formato de pesos | Checkpoint distribuido NeMo (`.distcp` particionado en `weights/` y configuracion en `context/`) |

## Arquitectura y entrenamiento

PepTron es un modelo generativo de secuencia a ensamble que emplea flow matching para modelar la distribucion de conformaciones de una proteina. Representa ensambles conformacionales con cualquier grado de desorden, cubriendo desde dominios plegados hasta regiones intrinsecamente desordenadas. La model card no detalla la arquitectura interna de la red (numero de capas, dimensiones, mecanismo de atencion), por lo que esos datos figuran como no disponibles.

El entrenamiento parte del PDB, al que se anaden ensambles sinteticos de regiones desordenadas generados con IDP-o. El checkpoint PepTron-base se preentrena sobre el PDB y posteriormente se ajusta sobre IDRome-o, un conjunto de ensambles sinteticos de las regiones desordenadas del proteoma humano, dando lugar al checkpoint PepTron recomendado. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Generacion de ensambles conformacionales de proteinas a partir de secuencias de aminoacidos.
- Modelado del continuo orden-desorden, incluyendo dominios plegados y regiones intrinsecamente desordenadas.
- Generacion de multiples conformaciones (ensambles) en lugar de una estructura estatica.
- Generacion condicionada por secuencia mediante flow matching.
- Inferencia por lotes desde un CSV con columnas `name` y `seqres`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo especializado en biologia estructural.

## Casos de uso

- Prediccion de ensambles de proteinas plegadas: dado un fichero CSV de secuencias, PepTron genera un conjunto de conformaciones que captura la variabilidad estructural de dominios con dinamica, util para estudios de funcion y estabilidad.
- Caracterizacion de regiones intrinsecamente desordenadas: el modelo representa explicitamente el desorden, permitiendo analizar proteinas sin estructura unica donde los predictores estaticos no son adecuados.
- Analisis del proteoma humano: el checkpoint PepTron, ajustado sobre IDRome-o, esta orientado a predecir ensambles de las regiones desordenadas del proteoma humano a escala.
- Investigacion de mecanismos de union y flexibilidad: los ensambles generados permiten estudiar conformaciones accesibles para interpretar sitios de interaccion y cambios conformacionales.
- Integracion en pipelines de biologia computacional: la inferencia por lotes desde CSV facilita procesar conjuntos de secuencias en flujos automatizados de analisis estructural.
- Benchmarking y validacion metodologica: el proyecto publica PeptoneBench y el conjunto IDRome-o en Zenodo, lo que permite reproducir y comparar predicciones de ensambles frente a otros metodos.
- Estudio de transiciones orden-desorden: al cubrir todo el continuo, el modelo sirve para analizar proteinas con dominios mixtos plegados y desordenados en una misma cadena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint de bioRxiv y a los datos de PeptoneBench en Zenodo para la evaluacion, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints NeMo ocupan aproximadamente 15 GB cada uno, lo que da una referencia del orden de magnitud de memoria necesaria para cargar los pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante el codigo propio de PepTron (no compatible con `transformers`); la inferencia se ejecuta con `run_peptron_infer.sh` apuntando `CKPT_PATH` al checkpoint descargado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los pesos se distribuyen como checkpoints NeMo (`.distcp`), no como safetensors ni GGUF, y no son cargables con `transformers`; requieren el codigo de PepTron.
- No se dispone de datos sobre sesgos, tasas de alucinacion o limitaciones de contexto en la informacion proporcionada.
- El modelo esta especializado en biologia estructural; no es un modelo de lenguaje general ni soporta tareas de texto, codigo o vision.
- Los ensambles de regiones desordenadas se entrenan con datos sinteticos generados por IDP-o, por lo que la fidelidad de las predicciones en zonas desordenadas depende de ese generador.
- La licencia CC BY 4.0 de los pesos permite uso comercial con atribucion; el codigo en GitHub esta bajo Apache 2.0. Debe respetarse la atribucion en ambos casos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.
- La fecha de creacion del repositorio (2026-12-18) indica que se trata de una publicacion reciente; conviene verificar la disponibilidad y estabilidad de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/PeptoneLtd/PepTron
- Preprint (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.10.18.680935
- Codigo (GitHub): https://github.com/PeptoneLtd/PepTron
- Datos (Zenodo): https://zenodo.org/records/17306061
- Generador de ensambles desordenados IDP-o: https://github.com/PeptoneLtd/IDP-o
