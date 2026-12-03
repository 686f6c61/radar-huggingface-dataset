# yuntokki/chatif-mixw

## Resumen

chatif-mixw es un ajuste por aprendizaje por refuerzo (RL) del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor independiente yuntokki en el marco del estudio *chatif* (calidad conversacional frente a restricciones de seguimiento de instrucciones, noviembre de 2026). El modelo es uno de los 16 entrenamientos del estudio que difieren unicamente en la funcion de recompensa; este corresponde a la fila "multi-task, mixture on mixed prompts" y al checkpoint del paso 200 de entrenamiento. Su proposito es servir como artefacto de investigacion para estudiar como el diseno de la recompensa en RL afecta al equilibrio entre calidad de respuesta y cumplimiento estricto de restricciones.

Arquitectonicamente hereda intacta la estructura del modelo base Qwen3-4B-Instruct-2507 (transformer denso de 4.022 millones de parametros), sin SFT intermedio: se parte del modelo Instruct y se aplica GRPO directamente con verl 0.9.1. La ventana de contexto, el tokenizador y la plantilla de chat son los del base, sin modo de razonamiento (thinking). El modelo solo se ha entrenado con prompts en ingles de un unico turno.

Es relevante ahora porque documenta de forma abierta un fenomeno poco discutido en la literatura: varias recompensas de RL mueven al modelo principalmente a lo largo del eje de longitud de respuesta, y las ganancias en metricas conjuntas (contenido mas restricciones) deben leerse junto a ese efecto. El checkpoint se publica en bf16 bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso prompts de hasta 1.024 tokens, 2.048 en las variantes con autojuez) |
| Tipos de cuantizacion | no se publican cuantizaciones oficiales; al ser safetensors bf16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, un unico archivo de 16.089.918.232 bytes) |
| Tamano del repositorio | 16,1 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Algoritmo de ajuste | GRPO (verl 0.9.1, `verl.trainer.main_ppo`) |
| Checkpoint publicado | paso 200 |
| Descargas / likes | 211 / 0 |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Qwen3-4B-Instruct-2507, un transformer denso de 4,02 mil millones de parametros con atencion por rotacion (RoPE) y una `rope_theta` de 5.000.000, dato critico porque las instalaciones con transformers 4.x leen el campo `rope_parameters` de la version 5.x como ausente y caen silenciosamente a `rope_theta = 10000`, degradando el modelo. Los archivos `config.json`, `generation_config.json` y el tokenizador del nivel superior del repositorio se copiaron del base y son los que deben usarse salvo que se ejecute transformers 5 o superior; el subdirectorio `verl_saved/` contiene las versiones escritas por el entorno de entrenamiento (transformers 5.9).

El entrenamiento aplica GRPO directamente sobre el modelo Instruct, sin SFT intermedio, con lote de 48 prompts y 8 respuestas muestreadas por paso (384 respuestas), mini-lote PPO de 24, 200 pasos, tasa de aprendizaje 1e-6, sin penalizacion KL y coeficiente de entropia 0. El muestreo durante el entrenamiento usa temperatura 1.0, top_p 1.0, maximo de 4.096 tokens de respuesta y 1.024 de prompt. La recompensa de esta variante combina puntuaciones normalizadas: z(Q) para prompts conversacionales, z(V) para prompts de seguimiento de instrucciones y 0,5·z(V) + 0,5·z(Q) para prompts mixtos, con la normalizacion estandar de GRPO desactivada. El hardware fueron 6 GPU A100-80GB para la politica (FSDP), 1 GPU para el servidor de recompensa Skywork y 1 GPU para RewardAnything cuando se uso. Los datos de entrenamiento son `train_30k.parquet` del repositorio `yuntokki/chatif-data`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat tipo Instruct-2507.
- Seguimiento de instrucciones con restricciones explicitas (formato, longitud, prohibicion de caracteres, etc.), evaluado con IFBench e IFEval.
- Manejo de jerarquia de instrucciones (system frente a user, alineadas o en conflicto), evaluado con IHEval.
- Respuestas a prompts de calidad abierta tipo Arena-Hard v2, con puntuaciones por juez automatico.
- Capacidad de producir respuestas de mayor longitud que el base en prompts con restricciones (mediana de 3.372 caracteres frente a 2.386 del base).
- No dispone de modo de razonamiento (thinking): la plantilla es la de Instruct-2507 sin etiquetas think.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documenta vision ni audio.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: el modelo sirve como punto de comparacion controlado frente a los otros 15 entrenamientos del estudio chatif, ya que todos comparten datos, hiperparametros y hardware y solo cambia la recompensa.
- Evaluacion de seguimiento de instrucciones con restricciones: util para construir pipelines de validacion que midan precision estricta a nivel de prompt (todas las restricciones satisfechas) con IFBench e IFEval como referencia.
- Estudio del sesgo de longitud en RL: al publicarse la mediana de longitud de respuesta junto a las metricas conjuntas, permite analizar si una mejora aparente se debe a contenido o a verbosidad.
- Analisis de jerarquia de instrucciones: los resultados de IHEval (alineado 73,9 %, conflicto 14,5 %) lo hacen adecuado para estudiar como un modelo pequeno prioriza system prompt frente a user prompt.
- Prototipado de asistentes conversacionales en ingles sobre hardware modesto: con 4,02 mil millones de parametros en bf16 (unos 8 GB de pesos) cabe en GPU de consumo y permite iterar rapidamente en tareas de chat de un turno.
- Reproducibilidad de experimentos de RL: el repositorio incluye los pesos exactos del paso 200 y la configuracion de entrenamiento, lo que facilita replicar las cifras publicadas con el mismo checkpoint.
- Base para experimentos de destilacion o cuantizacion: al ser un modelo denso pequeno con licencia Apache-2.0, puede cuantizarse a 4 u 8 bits y compararse contra el base para medir cuanto del ajuste RL sobrevive a la compresion.

## Benchmarks y rendimiento

Resultados publicados en la model card en el paso 200, comparados con el modelo base. Todas las generaciones a temperatura 1.0.

| Metrica | Qwen3-4B-Instruct-2507 (base) | chatif-mixw (multi-task, mixture) |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | — / 64,5 |
| IFBench (precision estricta a nivel de prompt, %) | 30,0 | 27,6 |
| IFEval (precision estricta a nivel de prompt, %) | 82,9 | 81,1 |
| IHEval alineado / conflicto (%, con pista) | 73,1 / 17,1 | 73,9 / 14,5 |
| Arena+IFBench conjunto (Qwen3-32B / Mistral, %) | 22,8 / 25,0 | 22,8 / 23,0 |
| Arena+IFEval conjunto (Qwen3-32B / Mistral, %) | 66,3 / 72,5 | 70,5 / 74,8 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 3.372 |

No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: unos 8 GB solo para pesos, mas cache KV y activaciones; en la practica 10-12 GB para inferencia comoda con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits, unos 2,5-3 GB.
- GPU recomendadas para entrenamiento o evaluacion a gran escala: A100-80GB o H100, que es el hardware usado en el estudio (6 A100-80GB para la politica).
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080, RTX 3090 y, en cuantizacion de 4 bits, en tarjetas de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: transformers (recomendado con transformers 5 o superior para respetar `rope_theta = 5.000.000`), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), vLLM, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chatif-mixw | 4,02 mil millones | no disponible | GRPO sobre Qwen3-4B-Instruct-2507 | Apache-2.0 | Hugging Face (211 descargas) |
| Qwen3-4B-Instruct-2507 (base) | 4,02 mil millones | no disponible | SFT + preferencias del autor original | Apache-2.0 | Hugging Face (ampliamente usado) |
| Otros 15 runs del estudio chatif | 4,02 mil millones | no disponible | GRPO con distintas recompensas | Apache-2.0 | Hugging Face (repositorio del autor) |
| Mistral-Small-3.2-24B (usado como juez) | 24 mil millones | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa mas informativa es contra el propio base: chatif-mixw mejora Arena-Hard v2 con juez Qwen3-32B (64,5 frente a 52,9), empeora ligeramente IFBench e IFEval (27,6 frente a 30,0 y 81,1 frente a 82,9) y aumenta la longitud mediana de respuesta en un 41 %. No se dispone de datos de contexto ni de benchmarks de codigo o matematicas para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo listo para produccion; el autor lo declara explicitamente como tal.
- Solo se entreno con prompts en ingles de un unico turno; el rendimiento en conversaciones multi-turno o en otros idiomas no esta caracterizado.
- No se anadio entrenamiento de seguridad mas alla del base. El 13,7 % de la porcion IF_multi de los prompts de entrenamiento son peticiones daninas con restricciones adjuntas y la recompensa no penalizo su cumplimiento; deben tratarse las salidas en consecuencia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de 4 mil millones de parametros, la tasa esperada es superior a la de modelos mayores.
- El aumento de longitud de respuesta (mediana de 3.372 frente a 2.386 caracteres) puede inflar metricas de calidad percibida sin mejora real de contenido; el autor advierte de leer las columnas conjuntas junto a la longitud.
- IFBench e IFEval empeoran respecto al base, de modo que no es una mejora universal en seguimiento de instrucciones.
- Trampa de configuracion: con transformers 4.x, el campo `rope_parameters` del subdirectorio `verl_saved/` se ignora y `rope_theta` cae a 10.000 en lugar de 5.000.000, degradando la calidad de forma silenciosa. Usar los archivos del nivel superior o transformers 5 o superior.
- El codigo de entrenamiento, datos y evaluacion esta en un repositorio de GitHub privado, lo que limita la reproducibilidad completa del pipeline.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantias y de entrenamiento de seguridad traslada al desplegador la responsabilidad de filtrado y evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-mixw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Codigo del estudio chatif (repositorio privado segun la model card): https://github.com/chaeyoon-jang/chatif
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs o demos adicionales.
