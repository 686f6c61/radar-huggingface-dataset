# tysirai/RAD-DINO-NIH-CXR

## Resumen

RAD-DINO-NIH-CXR v2 es un clasificador multilabel de radiografias de torax publicado por TysirAI sobre el codificador RAD-DINO de Microsoft. El modelo recibe una imagen (radiografia frontal) y devuelve logits y probabilidades para 14 hallazgos del dataset NIH ChestX-ray14 (atelectasia, cardiomegalia, efusion, infiltracion, masa, nodulo, neumonia, neumotorax, consolidacion, edema, enfisema, fibrosis, engrosamiento pleural y hernia). La arquitectura es un ViT con 86.591.246 parametros, con el codificador congelado y una cabeza lineal (una regresion logistica por hallazgo) entrenada sobre el split oficial de train_val (86.524 imagenes).

El modelo es relevante porque demuestra una receta reproducible de ajuste lineal sobre un codificador medical foundation model preentrenado con DINOv2 sin etiquetas, alcanzando un AUROC medio de 80,91 en el split de test oficial de NIH14. Esta distribuido como modelo "hosted" mediante la libreria `tysirai`, con pesos en safetensors y un repositorio de 0,3 GB, lo que facilita la evaluacion comparativa en un tablero publico de CXR.

No obstante, hay una advertencia critica de fuga de datos: el codificador base se preentreno sobre las 112.120 imagenes de NIH ChestX-ray14, incluido el split de test oficial, por lo que las metricas declaradas no representan el rendimiento de un modelo que nunca haya visto esas imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (RAD-DINO, preentrenado con DINOv2) con cabeza lineal multilabel |
| Parametros totales | 86.591.246 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponible (entrada de imagen, sin salida textual) |
| Licencia | MIT (pesos); Apache-2.0 (codigo); datos de entrenamiento bajo NIH Clinical Center terms |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador RAD-DINO de Microsoft (Perez-Garcia et al., *Exploring scalable medical image encoders beyond text supervision*, Nature Machine Intelligence, 2025), un ViT preentrenado sin etiquetas con el objetivo DINOv2 sobre 882.775 radiografias de torax procedentes de MIMIC-CXR, CheXpert, NIH ChestX-ray14 (las 112.120 imagenes, incluido el test oficial), PadChest y BRAX. Sobre ese codificador congelado, TysirAI anade una cabeza lineal de clasificacion multilabel: una regresion logistica de scikit-learn por cada uno de los 14 hallazgos, entrenada sobre caracteristicas estandarizadas (la estandarizacion se pliega dentro de la cabeza), con C = 0,0003 seleccionado por AUROC medio sobre el 10 % de los pacientes de train_val.

El ajuste se realizo sobre el split oficial train_val de NIH ChestX-ray14 (86.524 imagenes) siguiendo la receta `probe/1` documentada en `src/tysirai/packs/cxr/recipes/rad-dino-nih14-v1.yaml`. La interfaz expone `images` como entrada y dos salidas: `multilabel:logits` de forma `Tensor(B, K)` y `multilabel:probs` (opcional). No se reporta RLHF, DPO ni ajuste del codificador: el encoder permanece congelado.

## Capacidades

- Clasificacion multilabel de radiografias de torax en 14 hallazgos de NIH ChestX-ray14.
- Salida de logits y probabilidades por clase (`multilabel:logits`, `multilabel:probs`).
- Inferencia por lotes (forma `Tensor(B, K)`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades conversacionales.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues (la entrada es exclusivamente imagen).
- No dispone de modo thinking, vision general fuera de radiografia de torax, audio ni otras modalidades.

## Casos de uso

- Triaje automatizado en radiologia: el modelo puntua las 14 patologias de una radiografia frontal y permite priorizar estudios con alta probabilidad de neumotorax (AUROC 88,04) o cardiomegalia (87,77) en una cola de lectura.
- Etiquetado asistido de datasets: al devolver probabilidades por hallazgo, sirve para preanotar grandes volumenes de radiografias antes de revision humana, acelerando la construccion de conjuntos de entrenamiento.
- Investigacion comparativa de encoders medicos: al estar integrado en el tablero TysirAI CXR (protocolo `cxr/nih14@v1`), permite contrastar recetas de probing lineal sobre RAD-DINO frente a otros codificadores.
- Deteccion de hallazgos de baja prevalencia: clases como hernia (AUROC 91,5) o enfisema (85,96) pueden usarse como filtro preliminar en estudios retrospectivos de cohortes.
- Control de calidad de pipelines de imagen medica: el modelo puede ejecutarse sobre lotes de radiografias para detectar estudios con patrones anomalos antes de entrar en un flujo de analisis.
- Docencia y validacion de modelos: su receta reproducible (encoder congelado + regresion logistica) sirve como referencia didactica para entender el impacto de la fuga de datos en benchmarks medicos.
- Auditoria de sesgo y calibracion: las probabilidades por clase permiten analizar curvas ROC y calibrar umbrales por hallazgo en entornos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test oficial de NIH ChestX-ray14 (`tysirai/NIH-ChestXray14-Cls@v1`, protocolo `cxr/nih14@v1`), run `76e9f0913ad7ecda`, tablero TysirAI CXR 2026.2. No verificados (`verified: false`).

| Hallazgo | AUROC |
|---|---|
| Atelectasis | 76,54 |
| Cardiomegaly | 87,77 |
| Effusion | 80,86 |
| Infiltration | 69,96 |
| Mass | 82,85 |
| Nodule | 75,82 |
| Pneumonia | 71,41 |
| Pneumothorax | 88,04 |
| Consolidation | 73,99 |
| Edema | 84,98 |
| Emphysema | 85,96 |
| Fibrosis | 84,33 |
| Pleural thickening | 78,66 |
| Hernia | 91,50 |
| **Media (14 hallazgos)** | **80,91** (IC 95 %: 80,5-81,3) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,3 GB, por lo que los pesos en safetensors caben en cualquier GPU con al menos 1-2 GB de VRAM libre; el consumo real depende del tamano de lote y de la resolucion de entrada, no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de modelo (86,6 M de parametros) es viable en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, asi como en A100/H100 para lotes grandes.
- Cabe en GPU de consumo: si, dado el tamano del repositorio (0,3 GB); no se especifican requisitos minimos oficiales.
- Opciones de despliegue: la model card solo documenta la libreria `tysirai` (`tysirai.load("hf://tysirai/RAD-DINO-NIH-CXR@v2")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a LLM y no aplican a este clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO-NIH-CXR v2 | 86,6 M | Clasificacion multilabel CXR (14 hallazgos) | no aplica | MIT (pesos) | Hugging Face, via libreria `tysirai` |
| microsoft/rad-dino | no disponible en la informacion | Codificador de imagen medica (embedding) | no aplica | solo investigacion (segun README) | Hugging Face |
| Otros clasificadores NIH14 | no disponible | Clasificacion multilabel CXR | no aplica | no disponible | no disponible |

Nota: la comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico modelo comparable documentado es el codificador base `microsoft/rad-dino`, del que este modelo deriva.

## Limitaciones y advertencias

- Fuga de datos en el benchmark: el codificador RAD-DINO se preentreno con las 112.120 imagenes de NIH ChestX-ray14, incluido el split de test oficial. Las metricas de la tabla no corresponden a un modelo que nunca haya visto las imagenes de evaluacion.
- Uso clinico prohibido: la model card indica que RAD-DINO se comparte solo con fines de investigacion y no es apto para uso clinico.
- Licencia de datos: los datos de entrenamiento estan sujetos a los NIH Clinical Center terms, distintos de la licencia MIT de los pesos.
- Sesgos: no se documentan analisis de sesgo por subpoblacion (edad, sexo, etnia) en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion; no se reportan metricas de calibracion ni umbrales recomendados.
- Limitaciones de dominio: el modelo esta disenado para radiografias de torax frontales de los datasets citados; su comportamiento fuera de ese dominio no esta documentado.
- Idiomas: no disponible; la entrada es imagen y la salida son probabilidades, sin texto.
- Caveat de produccion: el modelo se distribuye como "hosted" mediante la libreria `tysirai`, por lo que la inferencia depende de esa dependencia externa y no de un formato estandar como ONNX o TorchScript.
- Metricas no verificadas: los resultados del model-index figuran con `verified: false`.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RAD-DINO-NIH-CXR
- Dataset de evaluacion: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Codificador base RAD-DINO: https://huggingface.co/microsoft/rad-dino
- Pesos originales de RAD-DINO: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper: Perez-Garcia et al., *Exploring scalable medical image encoders beyond text supervision*, Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
