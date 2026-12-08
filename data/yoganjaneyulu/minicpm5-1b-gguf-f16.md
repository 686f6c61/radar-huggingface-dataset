# yoganjaneyulu/minicpm5-1b-gguf-f16

## Resumen

MiniCPM5-1B GGUF F16 es una conversión a formato GGUF de precisión F16 del checkpoint openbmb/MiniCPM5-1B, publicada por el usuario yoganjaneyulu. No se trata de un modelo nuevo ni de un fine-tuning: es una conversión limpia realizada con el script `convert_hf_to_gguf.py` de llama.cpp usando `--outtype f16`, que preserva la plantilla de chat oficial (`chat_template.jinja`) del checkpoint original y no incorpora instrucciones adicionales en los pesos.

El modelo base pertenece a la familia MiniCPM de OpenBMB y cuenta con 1.080.632.832 parámetros (aproximadamente 1,08 mil millones), lo que lo sitúa en la categoría de modelos pequeños aptos para inferencia en CPU y GPU de consumo. La conversión está pensada específicamente para su uso en aplicaciones de generación aumentada por recuperación (RAG) sobre bases de conocimiento internas, con un Modelfile para Ollama y un flujo de aplicación que exige citar fuentes y responder "not found in the knowledge base" cuando no hay evidencia.

La relevancia de esta publicación es limitada pero práctica: ofrece pesos en F16 listos para llama.cpp y Ollama, con checksum SHA-256 incluido, lo que facilita la verificación de integridad y el despliegue local de un modelo pequeño para tareas de pregunta-respuesta sobre documentación. Al no haber datos de benchmarks ni información sobre el entrenamiento del modelo base en la información proporcionada, la ficha se limita a lo verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM de OpenBMB; la model card de la conversión no detalla la arquitectura) |
| Parametros totales | 1.080.632.832 (dato real de safetensors del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (esta conversión); el resto de cuantizaciones del modelo base no se detalla en la información disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base openbmb/MiniCPM5-1B (tipo de transformer, mecanismos de atención, composición del dataset o número de tokens de entrenamiento). Lo único verificable es que esta publicación es una conversión de formato, no un entrenamiento: la model card indica explícitamente que no se aplicó fine-tuning ni entrenamiento alguno y que los pesos no contienen instrucciones adicionales.

La conversión se realizó localmente con `convert_hf_to_gguf.py --outtype f16` de llama.cpp y conserva la plantilla de chat oficial del checkpoint original. El paquete incluye el archivo `MiniCPM5-1B-F16.gguf`, un `Modelfile` para Ollama, un archivo `SHA256SUMS` con el checksum SHA-256 de los pesos y el texto de la licencia Apache-2.0. La aplicación asociada opera con `think=false`, es decir, sin modo de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en formato chat, usando la plantilla oficial del modelo base.
- Respuesta fundamentada en evidencia recuperada (RAG): la aplicación asociada exige que las respuestas provengan solo del contexto recuperado.
- Citación de fuentes en formato `[1]`, `[2]` como parte del flujo de aplicación.
- Gestión explícita de ausencia de evidencia: devuelve "not found in the knowledge base" cuando no hay contexto suficiente.
- Listado de evidencia contradictoria cuando el contexto recuperado presenta conflictos.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue vía llama.cpp y Ollama.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Preguntas frecuentes internas: el modelo responde consultas sobre documentación corporativa usando únicamente el contexto recuperado, con la instrucción de citar fuentes numeradas y devolver "not found in the knowledge base" si falta evidencia.
- Base de conocimiento de soporte técnico: integrado en un pipeline RAG que recupera fragmentos de manuales y el modelo sintetiza respuestas citando los documentos de origen, lo que facilita la trazabilidad.
- Despliegue local en estaciones de trabajo: al ser un modelo de ~1,08 mil millones de parámetros en F16 (unos 2,2 GB de repo), puede ejecutarse con Ollama en equipos sin GPU dedicada de gama alta.
- Verificación de integridad en producción: el paquete incluye `SHA256SUMS`, lo que permite validar los pesos antes de desplegarlos en entornos controlados.
- Prototipado rápido de asistentes documentales: el `Modelfile` de Ollama permite crear el modelo con un solo comando y probar el flujo RAG con el CLI de la aplicación.
- Auditoría de respuestas contradictorias: el comportamiento definido de listar evidencia en conflicto es útil en dominios donde la documentación interna puede tener versiones divergentes.
- Entornos con requisitos de licencia permisiva: la licencia Apache-2.0 del modelo base facilita su uso en productos comerciales internos, sujeto a las obligaciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 2,2 GB solo para los pesos, más overhead de contexto y runtime de llama.cpp; en la práctica, entre 3 y 4 GB según la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para F16; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para mayor throughput, A100 o H100 no aportan ventaja significativa a este tamaño, salvo en despliegues por lotes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (incluye `Modelfile` en el repo); otras opciones como vLLM o TGI no se documentan para este paquete.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B GGUF F16 (esta ficha) | ~1,08 B | no disponible | Apache-2.0 | GGUF F16 | Conversión sin fine-tuning, orientada a RAG |
| openbmb/MiniCPM5-1B (modelo base) | ~1,08 B | no disponible | Apache-2.0 | safetensors (presumiblemente) | Checkpoint original; esta conversión deriva de él |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

La única comparación fundamentada es con el propio modelo base, del que esta publicación es una conversión de formato sin cambios en los pesos más allá de la precisión F16.

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado: cualquier expectativa de rendimiento debe referirse al modelo base openbmb/MiniCPM5-1B, cuyas características no se detallan en la información disponible.
- No se han publicado benchmarks ni evaluaciones de calidad en esta publicación; no hay evidencia de rendimiento en tareas concretas.
- La model card no documenta sesgos conocidos, pero al no haber información sobre los datos de entrenamiento del modelo base, no es posible descartarlos.
- Riesgo de alucinación inherente a los modelos de lenguaje; el flujo de la aplicación lo mitiga parcialmente exigiendo respuestas basadas solo en evidencia y citando fuentes, pero la garantía depende de la implementación.
- Longitud de contexto e idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingüe ni el límite de tokens de entrada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; conviene revisar el texto de la licencia incluido en el repo.
- Publicación con 0 descargas y 1 like en el momento de la consulta: no hay validación comunitaria ni reportes de uso en producción.
- La fecha de creación indicada (2026-12-08) es la que figura en los metadatos de Hugging Face; no se ha verificado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yoganjaneyulu/minicpm5-1b-gguf-f16
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- llama.cpp (herramienta de conversión): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
