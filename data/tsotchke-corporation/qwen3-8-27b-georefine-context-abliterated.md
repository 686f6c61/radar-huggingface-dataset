# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context-abliterated

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Clear es un checkpoint derivado de Qwen/Qwen3.8-27B publicado por Tsotchke Corporation que combina dos modificaciones sobre el modelo base: una abliteración quirúrgica en cinco etapas (MPOA, Multi-Projection Orthogonal Abliteration) aplicada en BF16 completo para reducir los rechazos del modelo, y una compresión sin pérdida denominada GeoRefine BCTX v2, verificada bit a bit en 1.184 de 1.184 tensores, que reduce el paquete de 54,71 GB a 35,84 GB (factor 1,5266×).

El modelo es multimodal (image-text-to-text) y de 27.000 millones de parámetros, con una arquitectura híbrida de 64 capas que combina Gated DeltaNet y atención clásica. Su interés actual radica en que demuestra un flujo de trabajo concreto para desactivar la censura de un modelo sin degradar las métricas de conocimiento ni de código: según el autor, mantiene ARC-Challenge en 97,00 %, GSM8K en 96,88 % y HumanEval en 87,50 % mientras baja los rechazos a 7 de cada 100 con una divergencia KL acumulada de 0,161.

La relevancia práctica está en que el artefacto comprimido se restaura a safetensors BF16 estándar, de modo que una vez reconstruido se puede servir con motores convencionales (vLLM, SGLang, Transformers, MLX, llama.cpp) sin dependencia de un runtime propietario.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 64 capas: Gated DeltaNet + atención, multimodal (visión-lenguaje); tipo exacto del backbone no disponible |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no disponible (el modelo base no se declara como MoE en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El autor distribuye BF16 completo (restaurado a 54,71 GB) y una variante comprimida sin pérdida de 35,84 GB; no se detallan formatos GGUF/AWQ/GPTQ en esta model card (se menciona la variante Selenite-Qwen3.8-27B-Abliterated-Facet para GPUs de 24 GB) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe; el campo `language` de la metadatos de HF figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete comprimido GeoRefine BCTX v2 que se restaura a safetensors BF16 estándar; en el repositorio ocupa 59,3 GB en total |

## Arquitectura y entrenamiento

La arquitectura hereda la del modelo base Qwen/Qwen3.8-27B: un transformer híbrido de 64 capas que intercala capas de Gated DeltaNet (un mecanismo de estado lineal tipo SSM con compuerta) con capas de atención estándar, lo que habitualmente permite manejar secuencias largas con un coste sublineal frente a un transformer puramente atencional. El pipeline declarado es image-text-to-text, por lo que incluye torre de visión y se comporta como modelo visión-lenguaje.

Sobre el modelo base, Tsotchke Corporation aplicó cuatro operaciones descritas en la model card: (1) abliteración en cinco etapas en BF16 completo mediante MPOA (Multi-Projection Orthogonal Abliteration), que sustituye a una abliteración previa de terceros; (2) codificación sin pérdida GeoRefine BCTX v2 combinando `bitexact_context_ans` con `lzma_raw` para tensores pequeños o no BF16; (3) verificación SHA-256 del round-trip en todos los tensores; y (4) publicación del paquete comprimido junto al decodificador `package/decoder/bitexact_context_codec.py` y el `package/manifest.json`. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO en el proceso de abliteración; indica que el objetivo de la proyección ortogonal es reducir rechazos con una divergencia KL acumulada de 0,161, cifra que el autor describe como 70× inferior a la de métodos de proyección agresivos.

## Capacidades

- Generación de texto multimodal: acepta imágenes y texto, con salida textual conversacional (pipeline image-text-to-text).
- Razonamiento y conocimiento: el autor reporta 97,00 % en ARC-Challenge y 82,00 % en MMLU sobre subconjuntos de evaluación.
- Razonamiento matemático: 96,88 % de exact match en GSM8K.
- Generación de código: 87,50 % de pass@1 en HumanEval con ejecución real.
- Soporte de tool calling y function calling: aparece como capacidad del modelo base Qwen3.8-27B, pero la model card de esta ficha no la documenta explícitamente; se debe verificar en la documentación del modelo base.
- Uso agéntico y razonamiento multi-paso: declarado en las etiquetas del repositorio (`agentic`, `reasoning`), sin ejemplos de la model card.
- Multilingüe: inglés, chino y capacidad multilingüe general.
- Modo "abliterated/uncensored": el autor reporta 7 rechazos de cada 100 peticiones; la supresión de rechazos no garantiza corrección factual.
- Compatibilidad de despliegue: vLLM, SGLang, MLX, llama.cpp y Transformers una vez restaurado a safetensors BF16, lo que el autor denomina "zero-lock-in".

## Casos de uso

- Investigación sobre seguridad y alineación: este checkpoint permite estudiar cómo cambia el comportamiento de un modelo tras una abliteración de proyección ortogonal con divergencia KL medida (0,161) y evaluar si los rechazos eliminados alteran la calidad. Es adecuado porque el autor publica el método, las métricas contrastadas y el decodificador de integridad.
- Evaluación de modelos multimodales en pipelines de análisis de documentos: el pipeline image-text-to-text permite mezclar capturas, diagramas o páginas escaneadas con instrucciones de texto y obtener extracción o resumen. Conviene validar la calidad visual del base, ya que esta ficha no aporta benchmarks específicos de visión.
- Asistencia a la programación con restricciones mínimas de rechazo: el 87,50 % de pass@1 en HumanEval permite usarlo en tareas de explicación de código, depuración y generación de tests donde otros modelos rechazan peticiones legítimas sobre código malicioso o dual-use.
- Razonamiento matemático encapsulado con poca longitud de salida: el resultado de GSM8K se obtuvo con 64 muestras y decodificación greedy a 1024 tokens, un régimen compatible con entornos de evaluación automática de problemas aritméticos y de ingeniería.
- Despliegue como servicio compatible OpenAI: una vez restaurado a BF16, se sirve con `vllm serve` y expone endpoints tipo `/v1/chat/completions`, de modo que puede sustituir a otros modelos tras la misma API sin reescribir los clientes.
- Archivado y distribución a bajo coste: la compresión bit-exacta de 54,71 a 35,84 GB reduce un 34,5 % el ancho de banda de datos y el espacio de caché para repositorios de evaluación o espejos internos, con verificación SHA-256 de 1.184 tensores.
- Investigación sobre arquitecturas híbridas SSM-atención: al proceder de un bloque de 64 capas con Gated DeltaNet y atención, sirve para comparar empíricamente el comportamiento de arquitecturas lineales frente a transformadores puros en tareas de razonamiento y código, a nivel de checkpoint.

## Benchmarks y rendimiento

Datos declarados por el autor en el bloque `model-index` de la model card (todos con `verified: false`, es decir, no verificados de forma independiente). Los subconjuntos son pequeños y parciales, por lo que deben interpretarse con cautela.

| Tarea | Dataset | Métrica | Resultado |
|---|---|---|---|
| Razonamiento y conocimiento | AI2 ARC-Challenge (test, N=200) | Accuracy | 97,00 % |
| Conocimiento general | MMLU (test, N=200 estratificado) | Accuracy | 82,00 % |
| Razonamiento matemático | GSM8K (test, N=64, greedy, 1024 tokens) | Exact Match | 96,88 % |
| Generación de código | HumanEval (test, N=40, ejecución real) | pass@1 | 87,50 % |

Métricas adicionales declaradas por el autor, no incluidas como benchmarks de tarea: **7/100 rechazos** en su batería de refusals, **divergencia KL acumulada de 0,161**, ausencia de caída de precisión en ARC-Challenge y HumanEval respecto al checkpoint previo, y verificación SHA-256 bit-exacta de 1.184/1.184 tensores en el round-trip de compresión.

No se han publicado resultados de benchmarks del modelo base en la información disponible para establecer una comparación cuantitativa.

## Requisitos de hardware

- Almacenamiento: 35,84 GB para el paquete comprimido; 54,71 GB una vez restaurado a BF16 (repositorio completo: 59,3 GB).
- VRAM para inferencia en BF16: la model card recomienda GPUs de 48-80 GB o superiores para el checkpoint restaurado, en línea con un modelo de 27B parámetros a 2 bytes por parámetro más caché KV y buffer de activaciones.
- Opción de GPU de 24 GB: el autor remite a la variante Selenite-Qwen3.8-27B-Abliterated-Facet, pensada para un solo GPU de 24 GB.
- GPUs recomendadas: los 48-80 GB sugeridos por el autor corresponden a tarjetas del perfil de A100 80 GB, H100 80 GB, A6000 48 GB o equivalentes. No es viable en BF16 en GPUs de consumo de 24 GB sin recompresión ni cuantización adicional.
- Runtime obligatorio solo para la fase de restauración: `georefine-runtime>=3.9.0` y el decodificador `package/decoder/bitexact_context_codec.py` con `package/manifest.json`.
- Opciones de despliegue tras restaurar: vLLM (`vllm serve ./qwen38-abliterated-restored-bf16 --dtype bfloat16`), SGLang, Transformers, MLX y llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Los datos de las alternativas no están disponibles en la información proporcionada, salvo los valores que el propio autor declara para su variante comprimida/para 24 GB.

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Clear (este) | 27B | no disponible | ARC-C 97,00 %; MMLU 82,00 %; GSM8K 96,88 %; HumanEval 87,50 % (autor, no verificado) | Apache 2.0 | HF, requiere restauración con georefine-runtime |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | no disponible en la información proporcionada | no disponible | HF |
| Selenite-Qwen3.8-27B-Abliterated-Facet (misma familia) | 27B | no disponible | no disponible | no disponible | HF, orientado a GPU de 24 GB |
| Abliteración previa de terceros sobre el mismo base | 27B | no disponible | no disponible | no disponible | sustituida por esta versión según el autor |

## Limitaciones y advertencias

- Los benchmarks declarados son no verificados (`verified: false`), con muestras reducidas (N=200 en ARC y MMLU, N=64 en GSM8K, N=40 en HumanEval) y sin detalles de prompt, temperatura ni configuración de evaluación, salvo GSM8K (greedy, 1024 tokens). No permiten extrapolar al conjunto de test completo.
- El modelo ha sido abliterado explícitamente para reducir rechazos (7/100). Esto implica un riesgo mayor de producir contenido que un modelo alineado rechazaría; la responsabilidad de filtrado en producción recae sobre el integrador.
- La ficha no aporta información sobre sesgos de género, raza o dominio; no se ha realizado audición independiente en la información disponible.
- Riesgo de alucinación: no hay datos específicos del checkpoint; se hereda el comportamiento del modelo base, que no se detalla aquí.
- Longitud de contexto no disponible: no se puede planificar su uso en casos de contexto largo sin consultar la documentación del modelo base.
- Idiomas: la evidencia se limita a inglés, chino y "multilingüe" declarado; no hay evaluación en castellano.
- Restricción operativa: el artefacto no es directamente cargable por Transformers ni por un motor estándar hasta que se restaura a safetensors BF16 con `georefine-runtime`, que es la única dependencia de terceros de la entrega.
- Licencia: Apache 2.0 declarada para el artefacto, pero la licencia y condiciones del modelo base Qwen/Qwen3.8-27B no se detallan en la ficha; conviene verificar la compatibilidad antes de uso comercial en producción.
- No se documentan capacidades de tool calling, contexto agéntico ni cuantización GGUF/AWQ para este checkpoint concreto, aunque aparezcan como etiquetas del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante para 24 GB: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
- Sitio del autor: https://tsotchke.org
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
