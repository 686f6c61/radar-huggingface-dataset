# PervasiveAutonomyLab/PersonaDrive

## Resumen

PersonaDrive es un agente de conduccion autonomo basado en vision-lenguaje-accion (VLA) desarrollado por el Pervasive Autonomy Lab de la Universidad de California en Irvine, presentado en IEEE/CVF WACV 2027. El modelo parte de SimLingo (a su vez construido sobre el backbone InternVL2-1B) y se afina para condicionar su conduccion en el estilo de conduccion de demostraciones humanas recuperadas de una base de datos vectorial: un mismo conjunto de pesos puede conducir de forma agresiva, neutra o conservadora segun el indice de recuperacion que consulte.

La innovacion central es el uso de recuperacion aumentada (RAG) combinada con aprendizaje en contexto: antes de predecir sus propios waypoints, el modelo recibe K = 2 puntos de contexto recuperados (imagen, historial de control, comando, puntos objetivo, comentario y waypoints ejecutados) que actuan como demostraciones few-shot. El modelo no recibe ninguna etiqueta de estilo; lo infiere de las demostraciones recuperadas.

Este checkpoint corresponde a la etapa 3 del pipeline (fine-tuning en contexto). Tiene 1.36 B de parametros totales, de los cuales solo unos 24 M se entrenan en esta etapa mediante adaptadores LoRA (r 32, alpha 64) sobre el modelo de lenguaje, el proyector vision-lenguaje, el adaptador de conduccion y el codificador de waypoints; el encoder de vision y los pesos base del LLM permanecen congelados. Esta disenado para evaluacion en el simulador CARLA 0.9.15 y el benchmark Bench2Drive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer multimodal; backbone InternVL2-1B (InternViT + LLM con LoRA) con adaptador de conduccion y codificador de waypoints |
| Parametros totales | 1.36 B (aproximadamente 24 M entrenados en esta etapa) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el modelo recibe K = 2 puntos de contexto recuperados por inferencia |
| Tipos de cuantizacion | no disponible (pesos en fp32 para los tensores entrenados y bf16 para los congelados) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict de un solo archivo (`pytorch_model.pt`, 1.96 GB); no es checkpoint de `transformers` ni PEFT |

## Arquitectura y entrenamiento

PersonaDrive es un VLA que combina un encoder de vision (InternViT, congelado) con un modelo de lenguaje (base de SimLingo, congelado) conectados mediante un proyector MLP (`mlp1`). Sobre el LLM se aplican adaptadores LoRA (r 32, alpha 64) almacenados sin fusionar. A esta pila se anaden un adaptador de conduccion y un codificador de waypoints, ambos entrenados en esta etapa. El modelo consume, por cada paso de inferencia, una imagen de camara, un comando de navegacion y K = 2 demostraciones recuperadas de una base de datos FAISS, y produce waypoints de conduccion.

El pipeline tiene tres etapas: (1-2) entrenamiento del cabezal de recuperacion, un modelo separado de aproximadamente 2 M de parametros que indexa y busca demostraciones humanas por estilo; (3) fine-tuning en contexto del modelo de conduccion para leer esas demostraciones como few-shot. El checkpoint liberado es la etapa 3, inicializada desde `RenzKa/simlingo` (epoch 013) y afinada sobre el simulador CARLA 0.9.15 con el benchmark Bench2Drive. El indice de recuperacion incluido (`normal`) cubre 54.040 frames del dataset de SimLingo. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Conduccion autonoma en simulacion cerrada (CARLA 0.9.15) con prediccion de waypoints.
- Condicionamiento por estilo de conduccion (agresivo, neutro, conservador) sin cambiar de pesos, solo cambiando el indice de recuperacion.
- Aprendizaje en contexto few-shot con K = 2 demostraciones recuperadas por paso.
- Razonamiento multimodal vision-lenguaje para interpretar escenas de trafico.
- Recuperacion aumentada sobre un indice FAISS de 54.040 frames.
- Capacidad de desactivar la recuperacion (`PERSONADRIVE_NUM_ICL=0`) para conduccion sin contexto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible en el sentido de agentes genericos; si ejecuta navegacion por rutas de forma secuencial en el simulador.
- Capacidades multilingues: solo ingles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en conduccion autonoma: evaluacion de agentes VLA en Bench2Drive sobre rutas CARLA, comparando estilos de conduccion con los mismos pesos.
- Estudio de personalizacion del comportamiento: simular conductores agresivos, neutros o conservadores cambiando unicamente el indice de recuperacion, util para analisis de seguridad y aceptacion de usuarios.
- Generacion de datos sinteticos de conduccion: producir trayectorias con distintos estilos para aumentar datasets de entrenamiento o validacion.
- Pruebas de robustez de planificadores: enfrentar el modelo a escenarios de trafico con condiciones variadas en CARLA para medir la sensibilidad al estilo recuperado.
- Benchmarking de tecnicas de RAG en robotica: usar el modelo como referencia para evaluar recuperacion en contexto aplicada a VLA.
- Docencia y divulgacion: demostraciones reproducibles de conduccion condicionada por demostraciones humanas en un simulador abierto.
- Investigacion en interpretabilidad de estilos: analizar como el modelo infiere el estilo a partir de las demostraciones sin etiqueta explicita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina del proyecto y al paper (arXiv 2606.12616) para los resultados completos, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 2 GB (fp32/bf16 mixto); se estima un consumo de VRAM de al menos 4-6 GB para cargar el modelo, sin contar el simulador CARLA.
- GPU recomendadas: NVIDIA Ampere, Ada o Hopper con soporte de bf16 y flash-attention 2 (por ejemplo A100, H100, RTX 4090, RTX 3090). Las GPU Blackwell requieren una version de PyTorch mas reciente que la 2.2.2 fijada.
- Cabe en GPU de consumo: si, en tarjetas Ampere o Ada con suficiente VRAM; el cuello de botella real es ejecutar CARLA en paralelo.
- Opciones de despliegue: el modelo se carga mediante el codigo del repositorio PersonaDrive; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI por ser un state dict personalizado.
- Latencia y throughput estimados: no disponibles. La evaluacion se realiza ruta a ruta con `scripts/eval/test_one_lb1_route.sh` en una GPU.
- Requisitos de sistema: Linux x86-64, CARLA 0.9.15, PyTorch 2.2.2 fijado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PersonaDrive | 1.36 B | K = 2 puntos de contexto recuperados | VLA con RAG e in-context learning para estilo de conduccion | Apache 2.0 | Hugging Face + codigo |
| SimLingo (`RenzKa/simlingo`) | no disponible | no disponible | VLA base para conduccion en CARLA/Bench2Drive | no disponible | Hugging Face |
| InternVL2-1B | 1 B | no disponible | VLM generalista | no disponible | Hugging Face |

La comparacion cuantitativa de rendimiento con estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado exclusivamente para simulacion en CARLA 0.9.15 y el benchmark Bench2Drive; no se ha validado en vehiculos reales.
- Solo soporta ingles.
- El checkpoint no es compatible con `transformers` ni PEFT; requiere el codigo del repositorio PersonaDrive y su entorno especifico.
- Depende de indices de recuperacion externos: sin el indice FAISS adecuado o sin completar el indice `normal` con los datos de SimLingo, el comportamiento puede degradarse.
- El estilo de conduccion se infiere de las demostraciones recuperadas; un indice mal construido o sesgado puede producir comportamientos no deseados.
- Riesgo de alucinacion en la interpretacion de escenas y en la generacion de waypoints, con posibles consecuencias de seguridad en simulacion.
- Requiere GPU NVIDIA Ampere/Ada/Hopper y PyTorch 2.2.2; las GPU Blackwell no estan soportadas con esa version.
- Aunque la licencia es Apache 2.0, el uso comercial en conduccion real exigiria validacion adicional fuera del alcance del modelo.
- No se han publicado cifras de benchmarks en la informacion disponible, lo que impide una evaluacion cuantitativa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/PervasiveAutonomyLab/PersonaDrive
- Pagina del proyecto: https://pervasiveautonomylab.github.io/personadrive-landpage/
- Paper (arXiv): https://arxiv.org/abs/2606.12616
- Codigo: https://github.com/PervasiveAutonomyLab/PersonaDrive
- Video demo: https://pervasiveautonomylab.github.io/personadrive-landpage/static/videos/demo_full.mp4
- Modelo base SimLingo: https://huggingface.co/RenzKa/simlingo
- Backbone InternVL2-1B: https://huggingface.co/OpenGVLab/InternVL2-1B
- Pagina del autor: https://mosrewa.github.io/
