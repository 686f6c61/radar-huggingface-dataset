# Sizzling-Brownie/Llama-3-8B-Abliterated-Q8_0-GGUF

## Resumen

Llama-3-8B-Abliterated-Q8_0-GGUF es la version cuantizada en formato GGUF (Q8_0) de Llama-3-8B-Abliterated, una variante "abliterada" de Meta-Llama-3-8B-Instruct creada por el usuario Sizzling-Brownie. La abliteracion elimina o reduce la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo responde a peticiones que el modelo original declina. Es un proyecto de aficionado, sin benchmarks formales ni red-teaming, pensado para investigacion sobre alineamiento y escritura creativa local por adultos.

El modelo conserva la arquitectura y el tamano del Llama 3 8B Instruct original (8.030.261.248 parametros) y se distribuye como un unico fichero GGUF de unos 8,5 GB en cuantizacion Q8_0, la de mayor calidad entre las cuantizaciones GGUF comunes. Incluye la plantilla de chat de Llama 3 incrustada en el fichero, por lo que funciona directamente en llama.cpp, Ollama y LM Studio.

Su relevancia actual es limitada pero concreta: sirve como referencia practica de hasta donde llega la abliteracion en un modelo de 8B y como ejemplo de flujo de cuantizacion con GGUF-my-repo. No es un modelo para produccion sin capas de seguridad propias, ya que sus salvaguardas integradas estan practicamente eliminadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), derivado de Meta-Llama-3-8B-Instruct |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8192 tokens) |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | GGUF (fichero llama-3-8b-abliterated-q8_0.gguf, ~8,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B Instruct: un transformer decoder-only con atencion por grupos (GQA) y tokenizador de Llama 3. No se ha reentrenado desde cero; el autor aplica abliteracion sobre los pesos del modelo instruct original mediante Arbitrary-Rank Ablation (ARA) con la herramienta Oathburn v2.2.0rc2, un fork de Heretic. La abliteracion identifica y proyecta fuera la direccion de rechazo en el espacio de activaciones, de forma que el modelo pierde la tendencia a negarse a responder.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en esta variante, ya que no se realizo entrenamiento adicional: solo la ablacion de pesos y, posteriormente, la cuantizacion a Q8_0 con GGUF-my-repo y llama.cpp. El autor indica que no ha medido formalmente el impacto de la cuantizacion Q8_0 sobre el comportamiento respecto al modelo en 16 bits.

## Capacidades

- Generacion de texto conversacional en ingles con la plantilla de chat de Llama 3 incrustada en el GGUF.
- Razonamiento y conocimiento general heredados de Llama 3 8B Instruct, con calidad no verificada tras la ablacion.
- Reduccion drastica de rechazos: en el modelo de 16 bits, 4 de 100 prompts del conjunto harmful_behaviors seguian provocando rechazo, frente a 98 de 100 en el modelo original.
- Escritura creativa y generacion de contenido sin filtros de rechazo aprendidos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue no disponible: el modelo esta etiquetado y probado solo en ingles.

## Casos de uso

- Investigacion sobre alineamiento y abliteracion: permite comparar el comportamiento del modelo original frente a la variante ablacionada con el mismo prompt y medir cambios en la tasa de rechazo y en la divergencia KL.
- Escritura creativa local por adultos: al no aplicar filtros de rechazo, resulta util para ficcion con temas que el modelo instruct original declina; se ejecuta en local con llama.cpp u Ollama sin enviar datos a terceros.
- Evaluacion de riesgos de seguridad: sirve como caso de estudio para medir cuanto se degrada la seguridad al eliminar la direccion de rechazo y para disenar capas de moderacion externas.
- Pruebas de cuantizacion GGUF: el fichero Q8_0 permite estudiar la fidelidad de la cuantizacion de 8 bits frente al modelo de 16 bits en un caso concreto.
- Experimentos de prompting en entornos aislados: util para probar plantillas de chat y estrategias de generacion en un modelo de 8B que cabe en una GPU de consumo.
- Base para destilacion o fine-tuning posterior en investigacion: al estar en GGUF y en 16 bits en el repo principal, se puede usar como punto de partida en pipelines experimentales.
- No es adecuado para atencion al cliente, moderacion, cumplimiento normativo ni ninguna aplicacion en la que la seguridad de las respuestas sea critica sin una capa de proteccion propia.

## Benchmarks y rendimiento

El autor solo publica dos metricas, medidas sobre el modelo de 16 bits y no sobre el fichero Q8_0:

| Modelo | Rechazos (de 100) | Divergencia KL |
|---|---|---|
| Meta-Llama-3-8B-Instruct (baseline) | 98 | 0 |
| Llama-3-8B-Abliterated (16 bits) | 4 | 0,0661 |

Los rechazos se cuentan con un scorer por palabras clave sobre 100 prompts de `mlabonne/harmful_behaviors`. La divergencia KL compara las probabilidades del primer token frente al original en 100 prompts de `mlabonne/harmless_alpaca`. No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion de capacidades, y el autor advierte explicitamente que no ha medido el efecto de la cuantizacion Q8_0 sobre el comportamiento.

## Requisitos de hardware

- VRAM o RAM estimada: unos 10 GB libres para pesos mas contexto, segun el autor.
- GPU recomendadas: el autor probo el modelo de 16 bits en dos T4; para el Q8_0 cabe en una GPU con 12 GB o mas, como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090.
- GPU de consumo: si cabe en tarjetas con 12 GB o mas de VRAM; en tarjetas de 8 GB habria que recurrir a una cuantizacion menor, que el autor no ha publicado.
- Opciones de despliegue: llama.cpp (`llama-cli --hf-repo ... --hf-file ... -cnv`), Ollama (`ollama run hf.co/Sizzling-Brownie/Llama-3-8B-Abliterated-Q8_0-GGUF:Q8_0`) y LM Studio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Abliterated-Q8_0-GGUF | 8B | no disponible (base: 8192) | 4 (medido en 16 bits) | Meta Llama 3 Community License | GGUF en Hugging Face |
| Meta-Llama-3-8B-Instruct | 8B | 8192 | 98 | Meta Llama 3 Community License | safetensors en Hugging Face |
| Llama-3-8B-Abliterated (16 bits) | 8B | no disponible | 4 | Meta Llama 3 Community License | safetensors en Hugging Face |

No se dispone de datos comparativos con otras variantes abliteradas de la comunidad (por ejemplo, otras versiones de Llama 3 8B sin censura) en la informacion proporcionada.

## Limitaciones y advertencias

- Sin salvaguardas integradas: el comportamiento de rechazo esta practicamente eliminado y el modelo intentara peticiones que el original declina; 4 de 100 prompts seguian provocando rechazo en la version de 16 bits.
- Riesgo de alucinacion: es un modelo de 8B y puede inventar hechos, incluidos datos sobre personas reales; hereda debilidades del base en fisica y aritmetica.
- Capacidad no evaluada: la ablacion y la cuantizacion pueden degradar razonamiento y conocimiento, y el autor no lo ha medido.
- Solo ingles: etiquetado y probado unicamente en ingles.
- Uso prohibido o desaconsejado: no debe emplearse para proteger a menores, moderacion ni cumplimiento normativo, ni desplegarse en entornos criticos sin una capa de seguridad propia.
- Licencia: Meta Llama 3 Community License, con la Acceptable Use Policy de Meta aplicable; el modelo es una obra derivada distribuida bajo la misma licencia.
- Proyecto de aficionado: el autor lo describe como no pulido, sin benchmarks formales ni red-teaming, y no ha publicado cuantizaciones mas pequenas como Q4_K_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Sizzling-Brownie/Llama-3-8B-Abliterated-Q8_0-GGUF
- Modelo base abliterado (16 bits): https://huggingface.co/Sizzling-Brownie/Llama-3-8B-Abliterated
- Modelo original: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Herramienta de abliteracion Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Heretic (proyecto original): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Licencia Meta Llama 3: https://llama.meta.com/llama3/license/
- Politica de uso aceptable: https://llama.meta.com/llama3/use-policy/
