# webmp3/Sakura-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Sakura-Qwen3.5-9B-Uncensored-GGUF es un modelo de lenguaje publicado en Hugging Face por el usuario webmp3 bajo el identificador `webmp3/Sakura-Qwen3.5-9B-Uncensored-GGUF`. Por el nombre se deduce que se trata de una variante del modelo Qwen3.5 de 9.000 millones de parametros, presumiblemente ajustada para eliminar los filtros de rechazo (uncensored) y distribuida exclusivamente en formato GGUF, el formato de cuantizacion empleado por llama.cpp y sus derivados. El repositorio ocupa 14,1 GB, lo que es coherente con varias cuantizaciones de un modelo de ~9B.

La informacion publica disponible es muy limitada: el repositorio no declara licencia, idiomas soportados ni pipeline, y en el momento de la consulta registra cero descargas y un unico "me gusta". No se ha publicado model card con detalles de entrenamiento, dataset, hiperparametros ni evaluaciones. Cualquier dato que no aparezca en la informacion proporcionada se marca como "no disponible" en esta ficha.

La relevancia de este modelo es, por tanto, acotada: se trata de un derivado comunitario sin trazabilidad documentada, util potencialmente para experimentacion local en entornos controlados, pero no recomendable como base para produccion sin una evaluacion propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, heredada de Qwen3.5) |
| Parametros totales | ~9B (deducido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo contiene 14,1 GB, compatible con varias cuantizaciones; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. Por la convencion de nombres de la comunidad, cabe esperar que sea un transformer decoder-only derivado de la familia Qwen3.5, con los mismos mecanismos de atencion y tokenizador que el modelo base, pero esto no esta confirmado en la informacion disponible. El sufijo "Uncensored" sugiere un ajuste fino (probablemente mediante LoRA o fine-tuning completo) orientado a reducir los rechazos del modelo base, aunque no se especifican los datos, el metodo ni el volumen de entrenamiento.

Tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto autoregresiva, presumiblemente heredada del modelo base Qwen3.5 (no verificada en la informacion disponible).
- Razonamiento y codigo: no disponible de forma explicita; dependera del modelo base subyacente.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible.
- Comportamiento "uncensored": segun el nombre, se espera una menor tasa de rechazos ante peticiones que el modelo base declinaria, aunque no hay documentacion que lo cuantifique.

## Casos de uso

- Experimentacion local en escritorio: al estar en formato GGUF, puede cargarse con llama.cpp u Ollama en un equipo con GPU de consumo, lo que facilita probar el modelo sin infraestructura dedicada.
- Investigacion sobre alineacion y filtros de rechazo: util para estudiar como varia la tasa de negativas de un modelo tras un ajuste "uncensored" respecto al base, siempre en un entorno controlado.
- Generacion creativa de ficcion sin restricciones tematicas: el ajuste apunta a reducir rechazos en narrativa adulta o temas sensibles, aunque requiere revision humana por riesgo de contenido inapropiado.
- Pruebas de robustez y red-teaming: sirve como sujeto de pruebas para evaluar mecanismos de moderacion en pipelines propios.
- Prototipado de asistentes conversacionales offline: al ejecutarse en local con llama.cpp, permite iterar en entornos sin conectividad ni envio de datos a terceros.
- Evaluacion comparativa de cuantizaciones GGUF: el tamano del repo (14,1 GB) sugiere varias variantes, utiles para medir el impacto de la cuantizacion en calidad y latencia sobre un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~9B en GGUF, una cuantizacion Q4_K_M ocupa del orden de 5-6 GB, Q5_K_M en torno a 6-7 GB y Q8_0 cerca de 9-10 GB; los valores exactos dependen de las cuantizaciones incluidas, no detalladas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 solo si se busca throughput elevado con lotes grandes.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas para cuantizaciones Q4, aunque no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no son la via natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Qwen3.5-9B-Uncensored-GGUF | ~9B (no confirmado) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3.5-9B (base, si existe publicamente) | ~9B | no disponible | no disponible | safetensors/GGUF | no disponible |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | safetensors/GGUF | Amplia |
| Mistral 7B Instruct | 7B | 32K | Apache 2.0 | safetensors/GGUF | Amplia |

La comparativa con Qwen3.5-9B no puede completarse porque no se dispone de datos verificados sobre ese modelo base en la informacion proporcionada. Frente a Llama 3.1 8B y Mistral 7B, el modelo de esta ficha carece de licencia declarada y de evaluaciones publicadas, lo que dificulta una comparacion rigurosa de rendimiento.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, metodo de ajuste ni evaluaciones, lo que impide auditar sesgos o calidad.
- Licencia no declarada: no puede asumirse uso comercial; en ausencia de licencia explicita, los derechos de uso son inciertos y conviene contactar con el autor antes de cualquier despliegue.
- Riesgo elevado de alucinacion: sin benchmarks ni evaluaciones, no hay evidencia de fiabilidad factua.
- El ajuste "uncensored" implica una mayor probabilidad de generar contenido sensible, ofensivo o inapropiado; requiere moderacion adicional en cualquier aplicacion expuesta a usuarios.
- Idiomas soportados no declarados: el rendimiento en castellano es desconocido.
- Contexto no declarado: no puede planificarse su uso en tareas de contexto largo sin verificacion empirica.
- Repositorio sin descargas ni validacion comunitaria: no hay senales de que el modelo haya sido probado de forma independiente.
- Formato exclusivamente GGUF: no apto para entrenamiento posterior ni para pipelines que requieran safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen3.5-9B-Uncensored-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
