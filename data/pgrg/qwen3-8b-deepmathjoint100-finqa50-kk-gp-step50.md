# PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gp-step50

## Resumen

Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gp-step50 es un ajuste fino (fine-tuning) experimental del modelo Qwen/Qwen3-8B publicado por el usuario PGRG en Hugging Face el 24 de diciembre de 2026. Se trata de un checkpoint derivado de Qwen3-8B, un transformer denso de 8.190.735.360 parametros con licencia Apache 2.0, orientado a generacion de texto conversacional.

El modelo ha sido entrenado mediante un procedimiento especifico en el que unicamente los gradientes en la posicion del prompt contribuyen a la actualizacion de Adam (con alpha = 1). El conjunto de datos de entrenamiento se describe como "Knights and Knaves" tras 100 pasos conjuntos de Adam sobre DeepMath-Hard y 50 pasos sobre MMOPD Finance; la etapa final de entrenamiento aplicada en este repositorio consta de 50 pasos con una tasa de aprendizaje de 1e-6 y semilla 42.

Es relevante como ejemplo de investigacion sobre tecnicas de entrenamiento selectivo de gradientes aplicadas a un modelo ya capaz de razonamiento, aunque su adopcion practica es muy limitada: no tiene descargas ni likes, no publica benchmarks y no documenta idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B, no documentada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 16,4 GB, incluye `checksums.json` con digests SHA256) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8,19 mil millones de parametros. El ajuste fino se realizo con una variante de Adam en la que solo los gradientes correspondientes a la posicion del prompt contribuyen a la actualizacion, con alpha = 1. El entrenamiento se estructura en dos fases: 100 pasos conjuntos sobre DeepMath-Hard y 50 pasos sobre MMOPD Finance, seguidos de la etapa final de 50 pasos documentada en este repositorio, con tasa de aprendizaje 1e-6 y semilla 42.

El conjunto de entrenamiento final se denomina "Knights and Knaves", un tipo de problema de logica clasico. No se documentan el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO despues del ajuste. La precision de inferencia indicada por el autor es BF16, y el repositorio incluye `checksums.json` para verificar la integridad de los pesos.

## Capacidades

- Generacion de texto conversacional en un modelo de tipo chat.
- Razonamiento y resolucion de problemas de logica tipo "Knights and Knaves", segun el conjunto de datos usado en el ajuste.
- Capacidades matematicas heredadas de Qwen3-8B y reforzadas por el entrenamiento sobre DeepMath-Hard.
- Capacidades financieras derivadas del entrenamiento sobre MMOPD Finance.
- Soporte de tool calling y agentes: no documentado especificamente en la ficha.
- Capacidades multilingues: no disponibles en los metadatos.
- Modo de razonamiento extendido (etiquetas think de Qwen3): no documentado en esta ficha, aunque el modelo base Qwen3-8B lo soporta.

## Casos de uso

- Prototipado de investigacion sobre entrenamiento selectivo de gradientes: el checkpoint ha sido disenado para experimentar con actualizaciones de Adam restringidas a la posicion del prompt, por lo que resulta util en entornos academicos para reproducir o comparar variantes.
- Evaluacion comparativa de fine-tuning sobre modelos Qwen3: sirve como punto de referencia intermedio entre Qwen3-8B base y checkpoints posteriores en estudios de ablacion.
- Generacion de problemas de logica y rompecabezas tipo Knights and Knaves: el ajuste sobre este dominio lo hace adecuado como generador o solucionador de acertijos logicos en entornos de prueba.
- Experimentos de razonamiento matematico: el entrenamiento sobre DeepMath-Hard permite usarlo como banco de pruebas para tareas de matematicas avanzadas.
- Tareas de analisis financiero exploratorio: el ajuste sobre MMOPD Finance lo orienta a ejercicios de preguntas y respuestas sobre contenido financiero.
- Investigacion en destilacion y consolidacion de checkpoints: al ser un checkpoint intermedio con 50 pasos finales, es util para analizar la evolucion de pesos y la dinamica de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para los pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 20-24 GB en GPU.
- GPU recomendadas: NVIDIA A100 40GB/80GB, H100, L40S; una RTX 4090 de 24 GB es suficiente para inferencia en BF16 con batch pequeno.
- Cuantizacion: no se documentan versiones cuantizadas en el repositorio; seria necesaria una conversion manual a GGUF/AWQ/GPTQ para reducir requisitos de VRAM.
- Opciones de despliegue: transformers (carga documentada en la ficha), vLLM, TGI y llama.cpp tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gp-step50 | 8,19 B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | No disponible |
| Qwen/Qwen3-8B (modelo base) | 8,19 B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Publicado por el equipo de Qwen |
| Otro fine-tuning de Qwen3-8B | No disponible | No disponible | Apache 2.0 | Hugging Face | No disponible |

## Limitaciones y advertencias

- El modelo no tiene descargas ni likes; no existe evidencia publica de uso ni validacion por terceros.
- No se publican benchmarks, por lo que no hay datos objetivos de rendimiento frente al modelo base.
- La informacion sobre lenguas soportadas, contexto efectivo y capacidades adicionales no esta disponible en los metadatos.
- El ajuste de solo 50 pasos finales con learning rate 1e-6 sugiere un cambio pequeno respecto a Qwen3-8B, por lo que puede no aportar mejoras sustanciales y si introducir regresiones no medidas.
- Se trata de un checkpoint experimental publicado con fines de investigacion; no se recomienda su uso directo en produccion sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3-8B.
- El conjunto de datos de entrenamiento combina dominios muy especificos (matematicas, finanzas, logica); el modelo puede mostrar sesgos hacia esos dominios.
- Riesgo de alucinacion propio de los modelos generativos de este tamano, especialmente sin evaluacion especifica.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gp-step50
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
