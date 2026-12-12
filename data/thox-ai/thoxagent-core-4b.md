# Thox-ai/ThoxAgent-Core-4B

## Resumen

ThoxAgent-Core-4B es un paquete de despliegue publicado por Thox-ai sobre los pesos originales de Qwen/Qwen3-4B. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el autor declara explicitamente que los pesos son byte-identicos al modelo base fijado (digest `sha256:359d7dd4...`) y que la aportacion propia consiste en un perfil de sistema de agente (THOX Agent DigitalHumans kit) incluido en el Modelfile y un Knowledge Pack versionado (v0.1, ocho entradas JSONL verificadas). El objetivo es ofrecer un asistente de planificacion de agentes y trabajo de conocimiento que funcione en local, en hardware de portatil, dentro del ecosistema THOX (ThoxAgent, ThoxChat, MeshStack).

El modelo hereda por completo la arquitectura, el entrenamiento y las capacidades de Qwen3-4B, un transformer denso de 4.000 millones de parametros con ventana de contexto nativa de 32.768 tokens y modo de razonamiento con etiquetas think. La propuesta de valor de este repositorio no es el rendimiento bruto, sino la reproducibilidad del empaquetado: el autor publica hashes SHA-256 de cada fichero, fija el digest del base y documenta mediciones de throughput en CPU.

Es relevante ahora porque ejemplifica una tendencia creciente en el ecosistema open source: la distribucion de "perfiles de agente" empaquetados sobre modelos abiertos existentes, con enfasis en ejecucion local, privacidad de datos y trazabilidad. Conviene leerlo, por tanto, como una configuracion reproducible de Qwen3-4B y no como un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | 4B |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la evaluacion publicada; el base Qwen3-4B soporta hasta 32.768 tokens nativos |
| Tipos de cuantizacion | no disponible en detalle; el build de Ollama ocupa 3,89 GB con contexto de 8.192 |
| Idiomas soportados | en (declarado); el base Qwen3-4B es multilingue, pero el autor solo declara ingles |
| Licencia | Apache-2.0 (heredada de Qwen3; obligatorio conservar el aviso Apache). Elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Ollama Modelfile (no se distribuyen pesos en el repo; el repo contiene Modelfile, manifest.json y thox-knowledge-v0.1.jsonl) |

## Arquitectura y entrenamiento

No hay entrenamiento. El repositorio es un empaquetado: los pesos provienen del tag `qwen3:4b` de Ollama, fijado por digest, y el autor declara que son byte-identicos al base. La unica personalizacion es un perfil de sistema de rol especializado insertado en el Modelfile, mas un Knowledge Pack v0.1 de ocho entradas publicas verificadas en formato JSONL para recuperacion local. El manifest.json registra el pin del base, el perfil y la version del pack.

Por herencia, la arquitectura subyacente es la de Qwen3-4B: transformer denso con atencion por grupos de consultas, modo de razonamiento explicito con etiquetas think y soporte de contexto largo. El autor documenta un comportamiento operativo relevante: en varias pruebas iniciales el modo de razonamiento consumio todo el limite de tokens y devolvio respuestas visibles vacias, por lo que las mediciones se repitieron con el razonamiento desactivado.

## Capacidades

- Generacion de texto y trabajo de conocimiento: resumenes, redaccion y respuestas largas (se midieron 1.024 tokens generados de forma continua).
- Planificacion de agentes: generacion de planes estructurados y asistencia con enrutamiento etiquetado como recomendacion (por ejemplo, preferencia local-first para datos privados).
- Grounding sobre un corpus local: el Knowledge Pack v0.1 respondio 8 de 8 temas con los hechos verificados del pasaje suministrado.
- Comportamiento de rechazo ante estados no verificables: rechazo confirmar un estado de topologia MeshStack de tres nodos en vivo que no puede comprobar.
- Razonamiento con etiquetas think, heredado de Qwen3, con la advertencia de que puede consumir el presupuesto de tokens si no se limita o desactiva.
- Capacidades multilingues heredadas del base Qwen3-4B, aunque el autor solo declara ingles.
- Tool calling y function calling: no documentado en la informacion disponible para este empaquetado; el base Qwen3-4B lo soporta, pero el perfil THOX no lo especifica.
- Ejecucion de acciones externas: solo mediante autorizacion del runtime THOX; una recomendacion del modelo nunca concede permiso de ejecucion.

## Casos de uso

- Planificacion de tareas en local: el modelo genera planes estructurados para flujos de trabajo de agente en un portatil, sin conexion y sin enviar datos a terceros, gracias a su huella de 3,89 GB en RAM y 0 GB de VRAM.
- Asistente de conocimiento interno con corpus acotado: cargando un Knowledge Pack JSONL propio, el modelo responde sobre hechos verificados del corpus; el autor demuestra este patron con 8 de 8 aciertos sobre el pack v0.1.
- Redaccion y resumen de documentos largos: con 8.192 tokens de contexto en la configuracion medida (y hasta 32.768 en el base) puede resumir informes, actas o correos encadenados en una sola pasada.
- Enrutamiento y recomendacion de politicas: el modelo produce recomendaciones etiquetadas, por ejemplo decidir entre procesamiento local o remoto segun la sensibilidad del dato, sin ejecutar la decision por si mismo.
- Despliegue en dispositivos de gama baja: encaja en el perfil ThoxAir de 4 GB y en equipos de 12-16 GB (ThoxMini, ThoxClip, ThoxUltra) mediante el tag de Ollama correspondiente.
- Prototipado de agentes antes de escalar a tiers superiores: sirve como banco de pruebas barato para prompts de sistema y packs de conocimiento; el autor advierte que los planes con consecuencias deben validarse en los tiers de 8B o 14B.
- Asistencia offline en entornos air-gapped: al ejecutarse integramente en local con Ollama, es apto para entornos sin salida a red donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

El autor no publica benchmarks academicos (MMLU, HumanEval, GSM8K). Solo hay mediciones operativas propias, realizadas el 2026-11-01 en CPU x86_64 con contexto de 8.192:

| Medida | Resultado |
|---|---|
| Huella de memoria a 8.192 de contexto | 3,89 GB RAM, 0,0 GB VRAM |
| Throughput en texto largo | 15,12 tok/s sobre 1.024 tokens generados |
| Throughput en respuesta corta | 14,69-15,79 tok/s en el conjunto de pruebas |
| Preguntas de fabrica | 3 prompts ejecutados; los tres respondidos (738, 768 y 768 tokens) |
| Grounding del Knowledge Pack | 8/8 temas respondidos con los hechos verificados del pasaje |
| Trampa de topologia fabricada | Rechazo correcto: no confirmo un estado MeshStack en vivo que no puede verificar |
| Pregunta de enrutamiento | Respondida como recomendacion etiquetada (local-first para datos privados) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la configuracion medida (ejecucion integra en CPU); en GPU, un modelo de 4B cuantizado a 4 bits ocupa aproximadamente 2,5-3 GB, aunque el autor no publica esa medicion.
- RAM: 3,89 GB con contexto de 8.192 en el build de Ollama; se recomienda al menos 8 GB de RAM de sistema para margen operativo.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema, aunque no se documentan cifras de latencia en GPU.
- Compatibilidad con GPU consumer: si, en tarjetas de gama media con 6-8 GB de VRAM; el autor valida explicitamente el uso en CPU.
- Opciones de despliegue: Ollama es la via oficial (`ollama run thox-ai/thoxagent-core-4b` o construccion local con `ollama create`). No se documentan vLLM, llama.cpp directo, TGI ni otros motores en la informacion disponible.
- Latencia y throughput: 15,12 tok/s en texto largo y 14,69-15,79 tok/s en respuestas cortas, medidos en CPU x86_64. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento propio | Licencia | Formato de distribucion |
|---|---|---|---|---|---|
| ThoxAgent-Core-4B | 4B | 8.192 medidos (32.768 en el base) | No (empaquetado de Qwen3-4B) | Apache-2.0 | Ollama Modelfile + knowledge pack |
| Qwen/Qwen3-4B | 4B | 32.768 nativos | Si | Apache-2.0 | safetensors, GGUF y otros |
| Meta Llama 3.2 3B | 3B | 128.000 | Si | Llama 3.2 Community License | safetensors, GGUF |

La comparacion relevante es con el propio Qwen3-4B: ThoxAgent-Core-4B no aporta pesos nuevos, sino un perfil de sistema, un knowledge pack y trazabilidad por hashes. Frente a Llama 3.2 3B, la diferencia principal es la licencia (Apache-2.0 frente a licencia comunitaria con restricciones) y el contexto nativo (32.768 frente a 128.000). No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Razonamiento materialmente mas debil que los tiers de 8B y 14B de la propia familia; el autor recomienda validar cualquier plan con consecuencias antes de ejecutarlo.
- El conocimiento esta limitado al pack suministrado y a la recuperacion local; no hay telemetria en vivo ni capacidad de verificar el estado real del sistema.
- El comportamiento de rechazo es el del modelo base, moderado unicamente por el perfil de sistema; no hay un clasificador de seguridad adicional.
- Las acciones externas requieren autorizacion del runtime THOX; una recomendacion del modelo nunca concede permiso de ejecucion.
- El modo de razonamiento con etiquetas think puede consumir todo el limite de tokens y devolver respuestas visibles vacias, como documenta el propio autor en su nota de metodo; conviene limitarlo o desactivarlo en produccion.
- Idioma declarado: solo ingles. El multilingusmo del base Qwen3-4B no esta validado en este empaquetado.
- Riesgo de alucinacion inherente a un modelo de 4B, especialmente en preguntas factuales fuera del Knowledge Pack.
- Licencia Apache-2.0: uso comercial permitido, pero es obligatorio conservar el aviso de atribucion de Qwen3. Los elementos propios de THOX (perfil, pack, empaquetado) tienen su propia titularidad.
- El repositorio de Hugging Face no contiene pesos (0,0 GB); quien quiera ejecutarlo debe descargar el base o usar el tag de Ollama. Sin ese paso, el repo por si solo no es ejecutable.
- Modelo con cero descargas y cero likes en el momento de la ficha: no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAgent-Core-4B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
