# tenzro/cellgemma-e4b-gguf

## Resumen

CellGemma E4B es un ajuste fino (fine-tune) del modelo Gemma 4 E4B de Google, especializado en la predicción de perturbaciones en datos de célula única (single-cell perturbation prediction). Este repositorio concreto, publicado por el usuario tenzro, no contiene los pesos originales en safetensors, sino una conversión al formato GGUF cuantizado en Q8_0 para su uso con llama.cpp. El modelo resuelve una tarea de biología computacional: dado un estado celular de partida y una perturbación génica, predecir la respuesta transcripcional resultante.

La relevancia de esta ficha radica en que permite ejecutar un modelo de dominio científico especializado en infraestructura de inferencia local (llama.cpp), algo poco habitual en modelos biológicos. La conversión incorpora dos modificaciones técnicas no triviales: el tratamiento de los aproximadamente 20.000 símbolos génicos como tokens de tipo USER_DEFINED para replicar el tokenizador de Hugging Face, y la conservación en F16 de los tensores FFN de las capas 0 a 4, ya que una cuantización Q8_0 estándar de esos tensores producía únicamente tokens de control.

El modelo cuenta con 7.730.531.626 parámetros totales según los safetensors del modelo base, un repositorio de 8,6 GB y licencia Apache-2.0. Está marcado explícitamente como de uso exclusivo en investigación y no apto para decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B, fine-tune para single-cell) |
| Parametros totales | 7.730.531.626 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona hasta 8192 tokens nuevos de generación) |
| Tipos de cuantizacion | Q8_0 (con tensores FFN de capas 0-4 en F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero cellgemma-e4b-Q8_0.gguf, 8.626.014.016 bytes) |

## Arquitectura y entrenamiento

El modelo base es google/cellgemma-e4b, un fine-tune de Gemma 4 E4B orientado a la predicción de perturbaciones en célula única. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base. La arquitectura subyacente es la de Gemma 4, un transformer decoder-only, aunque la ficha del repositorio GGUF no aporta detalles adicionales sobre innovaciones de atención o decodificación.

La conversión a GGUF introduce dos particularidades técnicas documentadas. En primer lugar, los cerca de 20.000 símbolos génicos son tokens añadidos de Hugging Face que ningún merge BPE genera; el script convert_hf_to_gguf.py los escribía como NORMAL, lo que provocaba que llama.cpp dividiera cadenas como "MYC" de forma distinta al tokenizador de referencia. El autor los marca como USER_DEFINED para que coincidan como cadenas completas, logrando que los ids de tokens del prompt sean idénticos a los de transformers en los dos ejemplos de la model card (4128 y 4484 tokens). En segundo lugar, una cuantización Q8_0 estándar generaba solo tokens de control; el autor identificó que los tensores FFN Q8_0 de las capas 0 a 4 causaban el problema y los mantiene en F16 (15 tensores, +0,37 GB), dejando el resto de pesos en Q8_0. La plantilla de chat está embebida y reproduce el wrapper exacto de la model card sin bloque de razonamiento.

## Capacidades

- Predicción de perturbaciones en célula única: dado un estado celular y una perturbación génica, genera la respuesta de expresión esperada.
- Manejo de vocabulario génico especializado: los ~20.000 símbolos génicos se tratan como tokens USER_DEFINED que coinciden como cadenas completas.
- Generación de texto conversacional con plantilla de chat embebida compatible con el wrapper de la model card.
- Inferencia compatible con endpoints (/v1/chat/completions) según los tags del repositorio.
- Ejecución en llama.cpp (probado con la build b9073 en CPU).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito; la plantilla no incluye bloque de pensamiento.

## Casos de uso

- Investigación en biología computacional: usar el modelo para predecir la respuesta transcripcional ante perturbaciones génicas en líneas celulares como tahoe o k562, replicando los ejemplos de la model card con sampling a temperatura 0,7 y hasta 8192 tokens nuevos.
- Reproducción de experimentos in silico: al coincidir los ids de tokens del prompt con transformers, permite comparar resultados entre la referencia de Google y la inferencia local en llama.cpp para validar pipelines.
- Prototipado local sin GPU: al estar en GGUF y ejecutarse en CPU con llama.cpp, sirve para explorar el modelo en estaciones de trabajo sin acelerador dedicado.
- Integración en pipelines de análisis genómico: el formato GGUF y la compatibilidad con endpoints facilitan su incorporación en flujos automatizados de evaluación de hipótesis de perturbación.
- Docencia y formación: permite ilustrar cómo un modelo de lenguaje especializado en biología procesa símbolos génicos y genera predicciones, con una huella de 8,6 GB manejable.
- Validación de conversiones GGUF: el repositorio documenta el proceso de corrección de tokenización y cuantización, útil como referencia para quien convierta otros modelos con vocabularios añadidos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye una comparación de fidelidad frente a la referencia de transformers de Google con decodificación greedy y 256 tokens nuevos:

| Ejemplo | Ids de prompt iguales | Mismo token en posición (de 256) | Prefijo común | Solapamiento top-50 +/-gen |
|---|---|---|---|---|
| tahoe | sí (4128) | 172 | 15 | 50/50 |
| k562 | sí (4484) | 164 | 65 | 45/50 |

Las diferencias observadas se atribuyen a intercambios de orden entre genes vecinos y a deriva normal de cuantización; los conjuntos de genes coinciden.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 8,6 GB; se necesita al menos esa cantidad de memoria (RAM o VRAM) más overhead del contexto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encaja en GPUs con 12-16 GB o más (por ejemplo, RTX 4090, A100, H100), aunque no se documentan pruebas.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 12 GB o más, dado el tamaño del fichero; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (probado en CPU con la build b9073); compatible con endpoints /v1/chat/completions.
- Latencia y throughput: no disponibles; la model card solo reporta ejecución en CPU sin cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El propio modelo base google/cellgemma-e4b en safetensors sería la alternativa directa para quien prefiera transformers en lugar de GGUF, pero no se aportan datos de rendimiento comparativo.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| tenzro/cellgemma-e4b-gguf | 7.730.531.626 | no disponible | Apache-2.0 | GGUF Q8_0 |
| google/cellgemma-e4b | no disponible en esta ficha | no disponible | Apache-2.0 | safetensors |
| Otros modelos de single-cell | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente que no es apto para decisiones clínicas.
- Riesgo de alucinación: como modelo generativo, puede producir predicciones de expresión plausibles pero incorrectas; requiere validación experimental.
- Diferencias de cuantización: aunque los conjuntos de genes coinciden, se observan intercambios de orden y deriva de cuantización frente a la referencia de transformers.
- Dependencia de la tokenización corregida: usar una conversión GGUF estándar (sin marcar los símbolos génicos como USER_DEFINED) rompe la coincidencia de prompts con el modelo de referencia.
- La cuantización Q8_0 estándar falla (solo genera tokens de control) si no se mantienen los tensores FFN de las capas 0-4 en F16.
- Idiomas soportados no documentados; el enfoque es de dominio científico y no multilingüe general.
- Sin datos de sesgos conocidos ni de rendimiento en producción; la licencia Apache-2.0 permite uso comercial, pero la restricción de investigación del modelo base debe respetarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tenzro/cellgemma-e4b-gguf
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Script de decodificación de etapa 2 mencionado en la model card: stage2_decode.py (referenciado en el repositorio, sin URL directa disponible)
- Script de conversión citado: convert_hf_to_gguf.py (herramienta de llama.cpp, sin URL directa en la información disponible)
