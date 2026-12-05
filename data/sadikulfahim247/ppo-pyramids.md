# sadikulfahim247/ppo-Pyramids

## Resumen

ppo-Pyramids es un agente de aprendizaje por refuerzo entrenado con el algoritmo Proximal Policy Optimization (PPO) para resolver el entorno Pyramids de Unity ML-Agents. Lo desarrolla el usuario sadikulfahim247 y se publica como un checkpoint de inferencia en formato ONNX, no como un modelo de lenguaje. Su proposito es servir como politica entrenada que un motor Unity puede cargar y ejecutar para controlar un agente dentro de esa escena concreta.

El entrenamiento combina PPO con Random Network Distillation (RND), una tecnica de curiosidad intrinseca que incentiva la exploracion en entornos con recompensas dispersas. El autor declara 1.000.000 de pasos de entrenamiento y una recompensa media final de 0.54 +/- 1.14, un valor bajo y con alta varianza que sugiere una politica todavia poco consistente.

No se trata de un modelo fundacional ni de un LLM: no tiene parametros en el sentido habitual de un transformer, no procesa lenguaje natural y no dispone de ventana de contexto. Es relevante unicamente como ejemplo reproducible de entrenamiento PPO con RND en ML-Agents y como artefacto de inferencia para ese entorno especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal para ML-Agents entrenada con PPO y RND (curiosidad intrinseca) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado a ONNX) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`Pyramids.onnx`), con `configuration.yaml` de entrenamiento |

## Arquitectura y entrenamiento

El agente sigue el esquema estandar de ML-Agents: una red neuronal que mapea observaciones del entorno a acciones, optimizada con PPO. PPO es un algoritmo de gradiente de politica con recorte de la relacion de probabilidades (clipping) para limitar la magnitud de cada actualizacion, lo que aporta estabilidad frente a metodos de politica pura. La novedad declarada en este caso es la incorporacion de Random Network Distillation: una red objetivo aleatoria y fija genera una representacion de cada observacion, y una red predictora entrenada intenta reproducirla; el error de prediccion se usa como recompensa intrinseca para empujar al agente hacia estados poco visitados.

El autor indica 1.000.000 de pasos de entrenamiento y una recompensa media final de 0.54 +/- 1.14. No se detalla la composicion del dataset (en RL no hay dataset en sentido clasico, sino interacciones con el entorno), ni hiperparametros concretos, ni si se aplicaron tecnicas adicionales como normalizacion de observaciones o curriculum. El archivo `configuration.yaml` incluido en el repositorio es la unica referencia a la configuracion de entrenamiento.

## Capacidades

- Control de un agente en el entorno Pyramids de Unity ML-Agents mediante inferencia ONNX.
- Exploracion guiada por curiosidad intrinseca (RND) durante el entrenamiento, orientada a entornos con recompensa dispersa.
- Inferencia local de baja latencia dentro del runtime de Unity ML-Agents.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de un LLM ni planificacion simbolica.
- No tiene capacidades multilingues: no procesa texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Inferencia en Unity: cargar `Pyramids.onnx` en el motor de ML-Agents para que el agente actue en la escena Pyramids sin reentrenar, usando la API de inferencia de la libreria.
- Reproduccion de experimentos: servir como referencia para comparar el efecto de RND frente a PPO sin curiosidad en el mismo entorno y con el mismo presupuesto de pasos.
- Punto de partida para fine-tuning: reutilizar los pesos como inicializacion en un nuevo entrenamiento con mas pasos o con ajuste de hiperparametros, dado el bajo rendimiento declarado.
- Docencia de RL: ejemplo minimo y descargable de un pipeline PPO + RND completo, util para explicar recompensas intrinsecas y clipping en PPO.
- Pruebas de integracion de ML-Agents: validar que el runtime de inferencia ONNX del motor carga y ejecuta correctamente un modelo exportado.
- Baseline en entornos de evaluacion: usar la recompensa declarada (0.54 +/- 1.14) como referencia inferior contra la que medir agentes nuevos en Pyramids.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Tarea | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Pyramids | mean_reward | 0.54 +/- 1.14 | no |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0.0 GB y el modelo ONNX es presumiblemente muy pequeno, por lo que la inferencia cabria en cualquier GPU consumer.
- GPU recomendadas: no disponible; para ML-Agents basta una GPU de gama media, aunque no se especifica.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del artefacto, aunque no se confirma con datos.
- Opciones de despliegue: runtime de inferencia de Unity ML-Agents con el archivo ONNX; no se documentan vLLM, llama.cpp ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (agentes PPO para Pyramids) en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento bajo y alta varianza: la recompensa media declarada es 0.54 +/- 1.14, lo que indica una politica poco fiable y con gran dispersion entre episodios.
- Entorno especifico: el agente solo esta entrenado para Pyramids; no generaliza a otras escenas ni tareas.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribucion, lo que impide asumir permiso de uso en produccion.
- Sin verificacion externa: los resultados del model-index estan marcados como `verified: false`.
- Sin informacion de sesgos: no aplica en el sentido de un LLM, pero no se documenta el comportamiento del agente en estados fuera de distribucion.
- Riesgo de sobreajuste al entorno de entrenamiento y de exploracion insuficiente pese a RND, dado el bajo retorno final.
- No es un modelo de lenguaje: no debe evaluarse con metricas tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/sadikulfahim247/ppo-Pyramids
- Unity ML-Agents (libreria): https://github.com/Unity-Technologies/ml-agents
