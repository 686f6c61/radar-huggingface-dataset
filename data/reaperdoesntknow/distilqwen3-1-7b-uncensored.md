# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen

DistilQwen3-1.7B-uncensored es un modelo de generacion de texto de aproximadamente 2.031 millones de parametros (1.7B nominales) publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se trata de un fine-tuning por SFT (supervised fine-tuning) sobre el modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, que a su vez es el resultado de una cadena de destilacion de conocimiento a partir de un modelo mayor de tipo mixture-of-experts (etiquetado 30B-A3B). La familia Qwen3 emplea una arquitectura transformer causal con atencion por grupos (GQA) y modo de razonamiento explicito.

El modelo se distribuye en formato safetensors, es compatible con transformers y text-generation-inference, y esta orientado a entornos edge por su bajo numero de parametros. El sufijo "uncensored" indica que el autor ha reducido o eliminado los mecanismos de rechazo y alineacion de seguridad del modelo base, lo que condiciona fuertemente su uso responsable. La model card es practicamente una plantilla autogenerada sin datos tecnicos rellenados, por lo que buena parte de las especificaciones no estan documentadas.

La relevancia actual del modelo es limitada pero concreta: ofrece una variante pequena (apta para GPU de consumo) de la familia Qwen3 con razonamiento destilado, publicada con 1.747 descargas en el momento de la consulta. No obstante, la ausencia de licencia declarada, de idiomas documentados y de evaluacion publicada obliga a tratarlo con cautela en cualquier despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Qwen3), con destilacion de conocimiento |
| Parametros totales | 2.031.739.904 (2.03B) |
| Parametros activos | no aplica (el modelo desplegado es denso; el profesor era MoE 30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors se puede cuantizar a GGUF/AWQ/GPTQ de forma externa |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4.1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B |
| Fecha de creacion | 2026-03-25 |
| Ultima actualizacion | 2026-12-03 |
| Descargas | 1.747 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3 en su variante de 1.7B parametros: un transformer causal decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion por grupos (GQA) y embeddings rotatorios (RoPE). Sobre esa base se aplico una cadena de destilacion de conocimiento: primero desde un profesor MoE de tipo 30B-A3B hacia el modelo intermedio Qwen3-1.7B-Distilled-30B-A3B, y despues un ajuste fino supervisado (SFT) mediante la libreria TRL para producir esta variante "uncensored".

La model card menciona un marco matematico propio del autor denominado Discrepancy Calculus (DISC), que descompone la distribucion de salida del profesor en componentes suaves, de salto y de Cantor mediante una identidad de malla, y define un operador de discrepancia local. No se aportan hiperparametros de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta la receta exacta de eliminacion de rechazos que justifica el sufijo "uncensored". Toda esta informacion figura como "no disponible" en la model card.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat (tag `conversational`).
- Razonamiento explicito heredado de Qwen3, con etiquetas think en la plantilla de chat original (no verificable en esta variante).
- Destilacion de capacidades de un profesor mayor, orientada a mantener calidad con un coste computacional reducido.
- Compatibilidad con text-generation-inference y endpoints compatibles, lo que facilita su despliegue como API.
- Uso en entornos edge por su tamano reducido (2.03B parametros).
- Capacidad "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base declinaria (comportamiento no documentado formalmente).
- Soporte de tool calling, agentes, vision o audio: no disponible / no documentado.

## Casos de uso

- Prototipado rapido en local: al ocupar unos 4 GB en precision completa y menos de 2 GB en cuantizacion de 4 bits, permite iterar en un portatil con GPU de consumo sin depender de la nube.
- Generacion de texto creativo sin filtros editoriales: el caracter "uncensored" lo hace adecuado para experimentacion con narrativa adulta o escenarios ficticios donde el modelo base aplicaria rechazos, siempre bajo responsabilidad del operador.
- Asistente conversacional de bajo coste: su formato chat y su ventana de contexto (no documentada) permiten construir bots de atencion sencilla en entornos con recursos limitados.
- Destilacion adicional: sirve como punto de partida para fine-tunings especificos de dominio con TRL, ya que se publica con safetensors y etiquetas de SFT.
- Despliegue en dispositivos edge o embebidos: su tamano permite ejecucion en Ollama o llama.cpp tras conversion a GGUF, util para demos offline.
- Investigacion sobre alineacion y seguridad: la variante uncensored es un caso de estudio para medir el efecto de eliminar rechazos sobre la calidad y la toxicidad del modelo.
- Evaluacion comparativa de cadenas de destilacion: permite analizar cuanto rendimiento del profesor MoE 30B-A3B se conserva en un alumno denso de 1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4.1 GB en fp16/bf16 (pesos completos), ~2.2 GB en cuantizacion de 8 bits, ~1.2 GB en 4 bits, mas overhead de KV cache.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070); A100/H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente toda la gama RTX y en muchas iGPU con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF), dado que el repo incluye safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored | 2.03B | no disponible | no disponible | Hugging Face |
| Qwen3-1.7B (oficial) | ~1.7B | 32K (segun documentacion oficial de Qwen3) | Apache 2.0 (segun documentacion oficial) | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32K (segun documentacion oficial) | Apache 2.0 (segun documentacion oficial) | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1.7B | 8K (segun documentacion oficial) | Apache 2.0 (segun documentacion oficial) | Hugging Face |

Nota: los datos de los modelos comparativos provienen de su documentacion publica oficial y no de la informacion proporcionada para este modelo; se incluyen solo como referencia de categoria. No se dispone de benchmarks comparativos para esta variante concreta.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada sin informacion tecnica real: no hay datos de entrenamiento, hiperparametros ni evaluacion.
- Ausencia de licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- El caracter "uncensored" implica que el modelo puede generar contenido toxico, ilegal o danino sin rechazo; requiere filtros externos y supervision humana.
- Riesgo elevado de alucinacion por su tamano reducido y por la cadena de destilacion.
- Idiomas y longitud de contexto no documentados; el rendimiento fuera del ingles (y posiblemente del chino) es incierto.
- Procedencia y metodologia de la destilacion no verificables de forma independiente; el marco DISC no esta publicado en un paper revisado por pares segun la informacion disponible.
- El modelo tiene 0 likes y un volumen de descargas modesto, lo que sugiere poca validacion por parte de la comunidad.
- No se recomienda su uso en aplicaciones medicas, legales o financieras sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
