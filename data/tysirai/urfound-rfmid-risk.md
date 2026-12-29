# tysirai/UrFound-RFMiD-Risk

## Resumen

UrFound-RFMiD-Risk es un modelo de clasificación de imágenes médicas publicado por TysirAI, construido como una sonda lineal (linear probe) sobre el codificador UrFound, un modelo de fundación para retina presentado en MICCAI 2024 (Yu et al.). La tarea es la clasificación multiclase del riesgo de enfermedad ocular en el conjunto RFMiD (Retinal Fundus Multi-disease Image Dataset), y resuelve el problema de obtener una cabecera de clasificación ligera y reproducible sobre representaciones congeladas de retina.

El modelo combina el codificador congelado UrFound (cargado externamente desde el repositorio `yyyyk/UrFound` en el commit `44c2700f`) con una regresión logística de scikit-learn estandarizada, ajustada sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD. La regularización (C = 0.001) se seleccionó por AUROC en el split de validación (640 imágenes, AUROC 0,9687). El resultado en el split de test oficial es AUROC 0,983, accuracy 0,944, balanced accuracy 0,923 y macro F1 0,916.

Es relevante por su enfoque de "probe" reproducible (receta `probe/1`) y su licencia MIT, pero debe tratarse con cautela: el codificador fue preentrenado con imágenes de RFMiD, incluidas las del split de test, por lo que las métricas no reflejan el rendimiento ante imágenes nunca vistas. El autor lo declara explícitamente como uso de investigación y no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder UrFound (retinal foundation model, MICCAI 2024) congelado + cabecera de regresion logistica lineal (scikit-learn) |
| Parametros totales | No disponible (el repositorio solo contiene la cabecera lineal; el encoder se carga externamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificacion de imagenes) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: varios (datasets publicos del paper FLAIR) y CC-BY-4.0 (RFMiD) |
| Formato de pesos | safetensors (cabecera); el encoder externo se carga desde `urfound_mm.pth` con comprobacion SHA-256 |

## Arquitectura y entrenamiento

El modelo no es un transformer de texto, sino un pipeline de visión: el backbok es el encoder UrFound ("Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling", MICCAI 2024), que se mantiene congelado y del que se extraen las representaciones `enc:features`. Sobre esas características se entrena una regresión logística con estandarización incorporada a la cabecera, usando C = 0,001.

El entrenamiento se realizó con la receta `probe/1` de TysirAI sobre las 1.920 filas del split de train de `tysirai/RFMiD-Cls@v1`, eligiendo C entre siete valores por AUROC en el split de validación (640 filas, AUROC 0,9687). La ejecución se hizo en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16, con semilla 0. Los datos de preentrenamiento del encoder provienen de los datasets públicos del paper FLAIR y de `tysirai/RFMiD-Cls@v1` (pretrain), mientras que el ajuste de la cabecera usa RFMiD (CC-BY-4.0).

## Capacidades

- Clasificación de imágenes de fondo de ojo en el riesgo de enfermedad de RFMiD (normal o anormal, clasificación multiclase según el pipeline `medical/classification/multiclass`).
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`).
- Interfaz simple: entrada `images` de tipo imagen, salida tensorial por lote `Tensor(B, C)`.
- Ingesta de imágenes retina en RGB redimensionadas a `(B, 3, H, W)`.
- Carga remota con verificación de integridad (SHA-256 del encoder externo).
- No dispone de soporte de texto, tool calling, agentes ni capacidades multilingües; es exclusivamente un clasificador visual.

## Casos de uso

- Investigación en cribado retiniano: uso del modelo como clasificador de referencia en estudios académicos sobre RFMiD, con la ventaja de que la cabecera es reproducible mediante una receta pública y licencia MIT.
- Punto de partida para ajuste fino ligero: congelar el encoder y sustituir la cabecera lineal por una más específica (por ejemplo, clasificación de retinopatía diabética) reutilizando las features `enc:features`.
- Generación de alertas de riesgo en pipelines de investigación: el modelo puede integrarse en un flujo que reciba imágenes de fondo de ojo y devuelva un score de riesgo para priorizar revisiones manuales en un estudio observacional.
- Evaluación comparativa de fundaciones de retina: al ser una sonda lineal estándar, permite medir de forma consistente la calidad de las representaciones del encoder UrFound frente a otros encoders.
- Validación de pipelines de datos: como ejemplo de pipeline completo (safetensors + encoder externo con hash) para comprobar que el flujo de carga y preprocesado de imágenes funciona de extremo a extremo en un entorno clínico simulado.
- Prototipado docente: el pipeline es lo bastante sencillo (una sonda lineal sobre un encoder congelado) para explicar en cursos de IA médica la diferencia entre evaluación con y sin fuga de datos, dado el solapamiento documentado del test.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados externamente), sobre el split de test de RFMiD (`tysirai/RFMiD-Cls`, v1) y la media del tablero `retina/rfmid-risk@v1` (revisión 2026.1):

| Metrica | Valor |
|---|---|
| AUROC | 98,28 (0,983; intervalo de confianza al 95 %: 0,974 a 0,990) |
| Accuracy | 94,38 |
| Balanced accuracy | 92,33 |
| F1 macro | 91,64 |

Aviso: estos resultados están afectados por solapamiento de datos (el encoder fue preentrenado con imágenes de RFMiD, incluido el split de test). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el encoder no está alojado en el repositorio y no se declara su tamaño; el repositorio ocupa 0,0 GB).
- GPU: el ajuste de la sonda se realizó en una NVIDIA L4; no se especifican requisitos mínimos de inferencia.
- GPU de consumo: no disponible; dependerá del tamaño del encoder UrFound (cargado externamente).
- Opciones de despliegue: la interfaz oficial es la librería `tysirai` (`tysirai.load("hf://tysirai/UrFound-RFMiD-Risk@v1")`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de visión con encoder.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada para otros clasificadores de RFMiD con la misma tarea. Las únicas referencias disponibles son el propio encoder UrFound (base de este modelo) y los datasets del tablero `Retina-RFMiD-Risk-Leaderboard-results`, pero sin cifras de otros modelos.

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UrFound-RFMiD-Risk (este) | Clasificación multisclase riesgo RFMiD | no disponible | no aplica | MIT | Hugging Face |
| UrFound (`yyyyk/UrFound`) | Encoder de fundación retinal | no disponible | no aplica | MIT | Hugging Face |
| Otros clasificadores RFMiD | Clasificación multisclase | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- No apto para diagnóstico: el autor indica explícitamente "research use only; not for diagnosis" y el ejemplo de la model card señala que la salida no es un diagnóstico.
- Fuga de datos en la evaluación: el encoder fue preentrenado con imágenes de RFMiD, incluido el split de test, por lo que las métricas reportadas no reflejan el rendimiento ante datos nunca vistos.
- Sesgos: no disponibles; no se documentan análisis de sesgo por edad, etnia, sexo o tipo de cámara.
- Alucinación: no aplica como tal (es un clasificador), pero existe riesgo de falsos positivos y negativos; el intervalo de confianza al 95 % del AUROC (0,974 a 0,990) indica variabilidad de la estimación.
- Restricciones de licencia: código y pesos MIT, pero los datos de entrenamiento tienen licencias mixtas (datasets del paper FLAIR y RFMiD CC-BY-4.0); conviene revisar su compatibilidad para uso comercial.
- Dependencia de pesos externos: el encoder se carga desde `yyyyk/UrFound` en un commit concreto y se verifica por SHA-256; la disponibilidad del clasificador depende de la permanencia de ese repositorio.
- Reproducibilidad parcial: la receta indica que el ajuste no registró un commit que contuviera el código; el encoder se leyó de una copia local, aunque la receta referencie el publicado.
- Entrada limitada a imágenes de retina RGB; no se especifica el tamaño de entrada ni el preprocesado más allá de convertir a RGB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-RFMiD-Risk
- Paper UrFound (MICCAI 2024): Yu et al., "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling"
- Código original: https://github.com/yukkai/UrFound
- Pesos originales del encoder: https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Repositorio del encoder: https://huggingface.co/yyyyk/UrFound
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Risk-Leaderboard-results/tree/2026.1
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/urfound-rfmid-risk-v1.yaml
- Ejemplo de imagen: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
- Licencia de ejemplos: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
