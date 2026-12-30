# tarvico/sireiq

## Resumen

SireIQ es el nombre comercial que Tarvico Inc. da a un asistente profesional orientado a negocio, tecnologia, productividad y resolucion de problemas. El repositorio de pesos aloja 7.241.732.096 parametros en formato safetensors con arquitectura Mistral, y la propia model card declara de forma explicita que los pesos son, en la practica, una copia de Mistral-7B-Instruct-v0.2 de Mistral AI en otro formato numerico (32 bits en lugar de bfloat16), sin evidencia de entrenamiento adicional ni ajuste fino.

El interes de esta ficha es, por tanto, doble. Por un lado, documenta el modelo base real que se esta sirviendo bajo la marca SireIQ (Mistral-7B-Instruct-v0.2, licencia Apache 2.0, contexto de 32.000 tokens en la version original). Por otro, sirve de caso practico de auditoria: la model card corrige afirmaciones anteriores (licencia MIT, base v0.3 y un supuesto fine-tuning LoRA con mas de 25.000 muestras) que no se sostienen tras comparar tensores, formas y vocabulario.

No hay resultados de evaluacion publicados para los usos declarados como "asistente de negocio". El modelo solo declara soporte de ingles, lo que condiciona fuertemente su uso en produccion para audiencias hispanohablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (decoder-only, atencion con ventana deslizante y GQA), heredada de Mistral-7B-Instruct-v0.2 |
| Parametros totales | 7.241.732.096 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No indicada en la model card; el modelo base Mistral-7B-Instruct-v0.2 soporta 32.000 tokens |
| Tipos de cuantizacion | Pesos publicados en 32 bits (float32); no se declaran versiones cuantizadas en el repo. Compatible con cuantizacion a posteriori (GGUF 4/5/8 bits, INT8, AWQ/GPTQ) por su arquitectura estandar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 29,0 GB, coherente con 7,24 B parametros en 32 bits) |

## Arquitectura y entrenamiento

La arquitectura es la de Mistral-7B-Instruct-v0.2: un transformer decoder-only con 291 tensores, atencion de consultas agrupadas (GQA) y ventana de atencion deslizante, con tokenizer BPE de vocabulario 32.000 y reglas de merge identicas a las de Mistral. La model card confirma que los 291 tensores tienen los mismos nombres y formas que el modelo de Mistral y que 74.496 numeros muestreados (256 por tensor, tomados del centro) coinciden exactamente. La unica diferencia verificada es el formato numerico: 32 bits frente al bfloat16 original.

No hay entrenamiento propio documentado. Tarvico no reclama fine-tuning, RLHF, DPO ni datos adicionales; el texto afirma que los pesos no muestran evidencia de entrenamiento adicional. Consecuentemente, el modelo hereda la alineacion conversacional y el regimen de instrucciones de Mistral-7B-Instruct-v0.2. Los propios pesos no se han modificado desde su primera subida el 9 de enero de 2026, segun el historial del repositorio.

## Capacidades

- Generacion de texto en ingles con formato conversacional (chat/instruct).
- Razonamiento basico y resolucion de problemas formulados en lenguaje natural.
- Asistencia en tareas de negocio, tecnologia y productividad (uso previsto declarado, sin evaluacion publicada).
- Soporte de instrucciones multi-turno segun la plantilla de Mistral Instruct.
- Generacion de codigo: no declarada en la model card; se hereda indirectamente la del modelo base.
- Tool calling / function calling: no declarado en la model card.
- Soporte de agentes y multi-step reasoning: no declarado.
- Modo thinking explicito: no disponible.
- Vision, audio y multimodalidad: no disponible.
- Capacidades multilingues: limitadas al ingles declarado (el modelo base tiene cierto multilingue residual, no garantizado por el autor).

## Casos de uso

- Asistencia en redaccion de documentacion tecnica en ingles: el modelo puede generar borradores de guias, notas de arquitectura y manuales a partir de instrucciones conversacionales, aprovechando su formato instruct.
- Apoyo a decisiones de negocio: borradores de analisis DAFO, planes de accion y resumenes de reuniones. Adecuado como generador de borradores que una persona revisa, no como fuente de verdad.
- Generacion de codigo en prototipos y scripts internos: al heredar la base Mistral-7B-Instruct-v0.2, es util para autocompletado y explicacion de fragmentos en un entorno de desarrollo con revision humana obligatoria.
- Chatbot de soporte en ingles: despliegue con vLLM o llama.cpp para respuestas multi-turno en un historial de hasta 32.000 tokens si se aplica la configuracion del modelo base.
- Motor local de privacidad: ejecucion en una unica GPU consumer (por ejemplo RTX 4090) para procesos internos que no pueden salir a un servicio en la nube, con cuantizacion a 4 bits.
- Base para experimentos de investigacion sobre auditoria de repositorios: sirve como ejemplo de diferenciacion entre marca comercial y modelo subyacente, util en estudios sobre trazabilidad de pesos.
- Generacion de documentacion de API y ejemplos de uso a partir de especificaciones en formato OpenAPI o descripciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion publicados para los usos previstos.

| Benchmark | SireIQ | Mistral-7B-Instruct-v0.2 (referencia) |
|---|---|---|
| MMLU | No disponible | No disponible en la informacion proporcionada |
| HumanEval | No disponible | No disponible en la informacion proporcionada |
| GSM8K | No disponible | No disponible en la informacion proporcionada |

## Requisitos de hardware

- VRAM para inferencia (pesos en 32 bits, tal como se publican): aproximadamente 28,9 GB solo para pesos, mas overhead de activaciones; requiere GPU de 32 GB o mas, o uso de CPU con cuantizacion.
- VRAM con cuantizacion: 4 bits -> ~4-5 GB; 5 bits -> ~5-6 GB; 8 bits -> ~8-9 GB (estimaciones basadas en 7,24 B parametros).
- GPU recomendadas: A100 40/80 GB y H100 para el formato publicado sin cuantizar; L40S o A6000 en cuantizacion 8 bits; RTX 4090 (24 GB) en 4-8 bits.
- GPU consumer: cabe en una RTX 4090 o RTX 3090 (24 GB) en 8 bits o inferiores, y en GPUs de 12 GB en 4 bits.
- Motores de despliegue: vLLM y TGI para servidor con GPU; llama.cpp, Ollama y LM Studio para cuantizacion GGUF en local; Transformers como referencia.
- Latencia y throughput: no disponibles; dependen del formato de pesos (32 bits es mas lento en memoria y calculo que bfloat16) y de la cuantizacion elegida.
- Nota operativa: comprobar `config.json`. La model card advierte de que `vocab_size` debe ser 32000; las versiones de ese archivo del 26 de junio de 2026 a su correccion indican 32768, lo que probablemente haga fallar la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SireIQ | 7,24 B | 32.000 tokens (heredado del base, no confirmado en la card) | Apache 2.0 | safetensors en 32 bits | Hugging Face, 7 descargas, 0 likes |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.000 tokens | Apache 2.0 | safetensors en bfloat16 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32.000 tokens ampliado con vocabulario de 32768 | Apache 2.0 | safetensors en bfloat16 | Hugging Face |
| Llama 3.1 8B Instruct | ~8 B | 128.000 tokens | Licencia de comunidad Llama | safetensors | Hugging Face |

En terminos funcionales SireIQ es equivalente a Mistral-7B-Instruct-v0.2; la diferencia practica reside en el uso de 32 bits (mayor espacio y menor rendimiento) y en el respaldo de un tercero no afiliado a Mistral AI. Mistral-7B-Instruct-v0.3 y Llama 3.1 8B Instruct ofrecen ventajas medibles en contexto y soporte de idiomas.

## Limitaciones y advertencias

- No hay evidencia de entrenamiento, ajuste fino ni evaluacion propios: cualquier afirmacion de mejora frente a Mistral-7B-Instruct-v0.2 debe tratarse como no sustentada.
- Riesgo de alucinacion: la propia model card advierte de respuestas incorrectas o inventadas; verificar cualquier dato importante.
- Sin mecanismos de moderacion: Mistral AI declara que su modelo no incluye moderacion y el autor confirma que no se ha anadido ninguna.
- Solo ingles declarado: no es apto para produccion en castellano sin evaluacion adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero obliga a conservar avisos de atribucion (ver NOTICE y MODIFICATIONS.md del repositorio).
- Formato de pesos en 32 bits: duplica el tamano frente al bfloat16 original y penaliza el rendimiento en memoria y latencia.
- Problema conocido de carga: `config.json` con `vocab_size` 32768 en versiones del 26 de junio de 2026 hasta su correccion; debe usarse 32000.
- Historial de la model card con descripciones incorrectas (licencia MIT, base v0.3, fine-tuning LoRA con mas de 25.000 muestras): no deben usarse esas afirmaciones.
- Repositorio con muy poca traccion (7 descargas, 0 likes) y sin soporte de mantenimiento declarado; no es afiliado a Mistral AI ni cuenta con su respaldo.
- Uso profesional: las respuestas son sugerencias y no sustituyen juicio profesional ni decision humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tarvico/sireiq
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Ficheros de licencia y atribucion del repo: LICENSE y NOTICE en https://huggingface.co/tarvico/sireiq/tree/main
- Registro de modificaciones: MODIFICATIONS.md en https://huggingface.co/tarvico/sireiq/blob/main/MODIFICATIONS.md
