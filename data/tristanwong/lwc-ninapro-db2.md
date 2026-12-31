# TristanWong/lwc-ninapro-db2

## Resumen

`TristanWong/lwc-ninapro-db2` es un par de redes convolucionales temporales (TCN) entrenadas como linea base para el reconocimiento de movimientos de mano a partir de electromiografia de superficie (sEMG). Forma parte del trabajo "Learning Without Clocks: Tie Invariance and the State Cost of Event Order" (arXiv:2610.37823), firmado por Han Wang, Yiling Ma, Jingyuan Bao, Wanjia Huang, Juntao Wu, Saiao Zhou y Yuman Nie, y cubre los conjuntos de retencion por repeticiones dentro de la misma persona del dataset NinaPro DB2.

El modelo no es un modelo de lenguaje: recibe 12 canales de senal preparada en formato channels-first (por ejemplo, un tensor `[batch, 12, 400]`) y devuelve 49 logits de clase, correspondientes a los gestos de NinaPro DB2. Su relevancia es metodologica: sirve como referencia reproducible para experimentos de "learning without clocks", un marco que estudia la invariancia frente a empates temporales y el coste de estado del orden de eventos en senales continuas.

El repositorio tiene un tamano de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y la model card no declara licencia ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal (TCN), variante `NINA28_TCN_STANDARD` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 400 muestras por canal en el ejemplo |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision nativa) |
| Idiomas soportados | no aplica (modelo de senal); etiqueta de idioma `en` en metadatos |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), con manifiesto `CHECKPOINT_MANIFEST.json` y verificacion SHA-256 |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional temporal (TCN) con dos checkpoints que cubren los holdouts de repeticiones dentro de la misma persona. La entrada son 12 canales de sEMG preparados en orden channels-first, con 400 muestras por canal en el ejemplo de la model card, y la salida son 49 logits de clase. El hash corto en el nombre de cada fichero distingue los dos checkpoints; el manifiesto `CHECKPOINT_MANIFEST.json` mapea cada checksum al fichero original del repositorio de GitHub.

No se especifican en la informacion disponible el numero de tokens o muestras de entrenamiento, la composicion del dataset mas alla de NinaPro DB2, ni si se empleo RLHF, DPO o tecnicas equivalentes (no aplicables a un clasificador de senal). La innovacion destacable es el marco "learning without clocks": invariancia frente a empates temporales y coste de estado del orden de eventos, aplicado a senales continuas. Los experimentos de transferencia entre personas usan clasificadores separados.

## Capacidades

- Clasificacion de gestos de mano en 49 clases a partir de 12 canales de sEMG.
- Reconocimiento de patrones temporales mediante convoluciones causales sobre ventanas de 400 muestras.
- Evaluacion en regimen within-person (holdouts de repeticiones de la misma persona).
- Interfaz PyTorch con carga verificada por SHA-256 mediante el loader del proyecto (`lwc.pretrained.loader`).
- Ejecucion en CPU para comprobaciones de interfaz con entradas sinteticas.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de capacidades multilingues: la etiqueta `en` es solo metadato del repositorio.

## Casos de uso

- Prototipado de interfaces mioelectricas: el modelo clasifica 49 gestos a partir de 12 canales de sEMG y sirve como punto de partida para prototipos de control de protesis o exoesqueletos, con la ventaja de ser una linea base reproducible y ligera.
- Reproduccion de resultados academicos: permite verificar las cifras archivadas (3.061/3.824 y 3.000/4.289 en los dos holdouts within-person) usando el protocolo y los datos originales de NinaPro DB2.
- Comparacion de metodos "clock-free": actua como referencia TCN estandar frente a la cual medir variantes que implementan invariancia de empates y coste de estado del orden de eventos.
- Validacion de pipelines de adquisicion sEMG: al fijar una interfaz concreta (12 canales, 400 muestras, 49 clases), sirve para comprobar que la preparacion de senal del sistema de captura es correcta antes de entrenar modelos propios.
- Investigacion en transferencia entre personas: los clasificadores separados del proyecto permiten estudiar el gap de generalizacion cross-person usando este checkpoint como base within-person.
- Docencia y formacion en procesado de senal: ejemplo minimo y autocontenido de carga de pesos, verificacion de integridad y ejecucion de inferencia en CPU con entradas sinteticas.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del TCN archivado en los dos holdouts within-person:

| Holdout | Aciertos | Total | Precision |
|---|---|---|---|
| Holdout within-person 1 | 3.061 | 3.824 | 80,0 % |
| Holdout within-person 2 | 3.000 | 4.289 | 69,9 % |

La model card advierte de que los metadatos no asignan los hashes individuales de fichero a cada una de las dos puntuaciones. No se han publicado resultados de benchmarks adicionales (matrices de confusion, F1 por clase, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el ejemplo oficial se ejecuta en CPU con un tensor `[1, 12, 400]`, lo que indica un modelo pequeno y apto para entornos sin GPU.
- GPU recomendadas: no disponible; cualquier GPU con soporte PyTorch es suficiente por el tamano reducido del checkpoint.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer, aunque no se publican cifras de memoria.
- Opciones de despliegue: PyTorch nativo mediante el paquete `lwc` del repositorio de GitHub; no se documentan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia interna del propio trabajo, el proyecto emplea clasificadores separados para los experimentos de transferencia cross-person, pero no se detallan sus arquitecturas ni sus resultados.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita de uso comercial; debe consultarse con los autores antes de cualquier despliegue productivo.
- Entrenado exclusivamente sobre NinaPro DB2 y evaluado en holdouts within-person; el rendimiento en otras personas u otros sensores no esta caracterizado en la informacion disponible.
- Los experimentos cross-person requieren clasificadores separados, lo que sugiere una generalizacion limitada entre sujetos.
- La asignacion de cada hash de checkpoint a cada una de las dos puntuaciones de evaluacion no esta documentada.
- No se incluyen grabaciones crudas ni etiquetas individuales de evaluacion, por lo que la reproduccion completa exige acceder al dataset NinaPro DB2 original y al protocolo del proyecto.
- Riesgo de sobreajuste al protocolo de preparacion de senal: la entrada debe seguir exactamente el formato channels-first con 12 canales; desviaciones en el preprocesado invalidan las predicciones.
- El modelo no es un LLM: no debe evaluarse con criterios de generacion de texto, alucinacion o sesgo linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/TristanWong/lwc-ninapro-db2
- Paper: https://arxiv.org/abs/2610.37823
- Repositorio GitHub: https://github.com/TristanWH/learning-without-clocks
- Definiciones del modelo: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/lwc/pretrained/loader.py
- Preparacion de datos: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/benchmarks/DATA_PREPARATION.md
- Ejemplos de entrada para todas las variantes: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/scripts/smoke_pretrained.py
- Manifiesto de checkpoints: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/checkpoints/CHECKPOINT_MANIFEST.json
