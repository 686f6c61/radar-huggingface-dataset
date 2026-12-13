# SZLHOLDINGS/SZL-Qwen2.5-7B-Instruct-GGUF

## Resumen

SZL-Qwen2.5-7B-Instruct-GGUF es una republicación de los pesos de Qwen2.5-7B-Instruct de Alibaba Qwen, empaquetados en formato GGUF con cuantización Q4_K_M por parte del publicador lmstudio-community. El repositorio lo mantiene SZLHOLDINGS (Stephen Lutar) y no introduce ningún entrenamiento, ajuste fino, fusión ni evaluación propia: se trata exclusivamente de una copia del archivo cuantizado, duplicada y podada a un único fichero, con el objetivo declarado de servir como paquete de revisión local sin claves para la lane szl-ouroboros.

El modelo subyacente, Qwen2.5-7B-Instruct, es un transformer decoder-only denso de 7.615.616.512 parámetros, con licencia Apache-2.0 y capacidad conversacional e instrucciones. La relevancia de este repositorio concreto es de trazabilidad: fija un pin exacto (un solo archivo Q4_K_M de 4.683.073.952 bytes con sha256 documentado) para que un pipeline de revisión pueda consumir un GGUF de un repositorio propio en lugar del fallback de 1.5B que fallaba cerrado.

No debe confundirse con un modelo nuevo ni con una variante mejorada. Es un artefacto de empaquetado y procedencia: el valor técnico reside en la reproducibilidad del pin, no en capacidades adicionales sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada para esta ficha (el quickstart usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only denso de aproximadamente 7,6 mil millones de parametros, con atención por causalidad estándar y entrenamiento en dos fases (preentrenamiento y ajuste por instrucciones). Sin embargo, la informacion proporcionada para este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO; esos datos corresponden a la model card original de Qwen, que no se incluye aqui, por lo que se marcan como no disponibles en esta ficha.

La innovacion tecnica de este repositorio no es arquitectonica sino de empaquetado: se republica un unico archivo Q4_K_M generado por lmstudio-community, con bytes y sha256 fijados (3e357ab3eda2c442f25c0080bb8998eedc05fd16ce1728eacff9ccc5c3d240c6). El autor declara explicitamente que no hay entrenamiento, ajuste fino, fusion ni reclamacion de calidad sobre el estado del arte, y que la perdida por cuantizacion frente al bf16 original es inherente a Q4_K_M y no ha sido medida.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Seguimiento de instrucciones y respuestas en formato dialogo.
- Razonamiento y matematicas basicas a nivel de modelo de 7B, sin datos de benchmark en este repositorio.
- Generacion de codigo, sujeta a la calidad del modelo base y a la perdida por cuantizacion Q4_K_M.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este repositorio; depende de las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: los metadatos del repositorio declaran unicamente en; no se confirman otros idiomas en esta ficha.
- Modo thinking, vision o audio: no disponibles en este repositorio.

## Casos de uso

- Revision local sin claves en pipelines de investigacion: el pin exacto (archivo, bytes y sha256) permite que un runner de revision consuma un GGUF de repositorio propio y verifique integridad antes de ejecutar, evitando el fallback que fallaba cerrado.
- Pruebas de humo de infraestructura llama.cpp: sirve para validar despliegues de llama-server u Ollama con un modelo de 7B cuantizado y contexto configurable (el quickstart usa 8192).
- Evaluacion de cadenas de retrieval en local: la etiqueta retrieval del repositorio sugiere su uso en lane de revision con recuperacion, aunque el modelo en si es de generacion de texto.
- Reproducibilidad de experimentos: al fijar sha256, cualquier resultado obtenido puede atribuirse a un artefacto binario concreto, lo que facilita la auditoria.
- Prototipado de asistentes conversacionales en maquina local: un 7B en Q4_K_M cabe en GPU de consumo y permite iterar sin coste de API.
- Formacion y docencia: ejemplo practico de empaquetado GGUF, verificacion de integridad y despliegue con Ollama o llama.cpp.
- Baseline de comparacion: punto de referencia cuantizado para medir el efecto de la cuantizacion frente al bf16 original en tareas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no hay evaluacion del estate ni reclamacion de calidad, y que la perdida por cuantizacion Q4_K_M no ha sido medida.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 4.683.073.952 bytes (aproximadamente 4,4 GiB), por lo que la inferencia completa cabe en torno a 5-6 GiB de VRAM con overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el archivo completo; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 son opciones validas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; con menos VRAM puede ejecutarse parcialmente en CPU mediante offload.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (via Modelfile), y cualquier runtime compatible con GGUF; vLLM y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la configuracion de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SZL-Qwen2.5-7B-Instruct-GGUF | 7.615.616.512 | no disponible | GGUF Q4_K_M | apache-2.0 | Republicacion con pin exacto; sin evaluacion propia |
| Qwen/Qwen2.5-7B-Instruct | 7.615.616.512 | no disponible en esta ficha | safetensors (bf16) | apache-2.0 | Modelo base original de Alibaba Qwen |
| lmstudio-community/Qwen2.5-7B-Instruct-GGUF | 7.615.616.512 | no disponible en esta ficha | GGUF (multiples cuantizaciones) | apache-2.0 | Origen de la cuantizacion Q4_K_M republicada |

La comparativa se limita a la cadena de procedencia porque la informacion proporcionada no incluye datos de rendimiento de alternativas de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado: cualquier expectativa de mejora sobre Qwen2.5-7B-Instruct es infundada.
- Perdida por cuantizacion Q4_K_M inherente y no medida por el autor; puede degradar tareas sensibles a precision.
- Uso previsto declarado: inferencia local sin claves para revision de investigacion; no destinado a produccion segun la model card.
- Idiomas: los metadatos solo declaran en; el soporte multilingue del modelo base no se confirma en este repositorio.
- Riesgo de alucinacion: propio de un modelo de 7B sin evaluacion especifica en este paquete.
- Sesgos: no documentados en la informacion proporcionada; se heredan del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluacion; la responsabilidad de validacion recae en el usuario.
- Verificar siempre el sha256 antes de usar el archivo, tal como indica el quickstart.
- Contexto: el quickstart configura 8192 tokens, pero la longitud maxima no se declara en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZLHOLDINGS/SZL-Qwen2.5-7B-Instruct-GGUF (URL corregida: https://huggingface.co/SZLHOLDINGS/SZL-Qwen2.5-7B-Instruct-GGUF)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Origen de la cuantizacion: https://huggingface.co/lmstudio-community/Qwen2.5-7B-Instruct-GGUF
- Ledger de recibos: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
