# usernamebetter/ornith-epoch-1

## Resumen

Ornith-epoch-1 es un modelo de lenguaje de tipo vision-language publicado por el usuario `usernamebetter` en Hugging Face en formato GGUF, convertido mediante la herramienta de Unsloth. Los metadatos del Hub indican un total de 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) y un tamaño de repositorio de 16,1 GB, con etiquetas que lo vinculan a la familia Qwen 3.5 y a su uso en `llama.cpp`.

El modelo se distribuye en dos cuantizaciones (Q4_K_M y Q8_0) más un proyector multimodal (`mmproj`) en BF16, lo que indica que combina un decodificador de texto con un codificador visual. Su nombre ("Ornith-agent-epoch1") y la referencia a "agent" sugieren un ajuste orientado a tareas de agente, aunque el autor no documenta el proceso de entrenamiento ni los datos utilizados.

Es relevante ahora porque los GGUF de la familia Qwen 3.5 son directamenteEjecutables en `llama.cpp` y compatibles con el servidor de inferencia local, lo que permite desplegar un modelo de ~9B con capacidad multimodal en hardware de consumo sin depender de APIs en la nube. La información pública disponible es muy escasa (0 descargas, 0 likes, sin licencia ni idiomas declarados), por lo que esta ficha recoge únicamente lo verificable en el Hub y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 con componente vision-language (detalles no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (proyector multimodal BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponibles en el repo) |

## Arquitectura y entrenamiento

La model card no proporciona detalles arquitectónicos más allá de la etiqueta `qwen3_5` y la naturaleza vision-language-model. Por los archivos publicados se puede inferir que el repositorio contiene un decodificador de texto de aproximadamente 8,95B parámetros cuantizado en dos niveles (Q4_K_M y Q8_0) y un proyector multimodal encargado de alinear la entrada de imágenes con el espacio de embeddings del texto, separada en `mmproj-Ornith-agent-epoch1.BF16.gguf`.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste por instrucciones, RLHF o DPO, ni sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). El nombre del fichero principal, `Ornith-agent-epoch1`, indica un ajuste orientado a agentes en su primera época, pero el autor no documenta el procedimiento ni el rendimiento obtenido.

## Capacidades

- Generación de texto conversacional en formato de chat (`--jinja` habilitado en los ejemplos de uso).
- Comprensión visual: el fichero `mmproj` permite pasar imágenes junto a texto mediante `llama-mtmd-cli`.
- Uso como agente: el nombre del modelo y la etiqueta `agent` sugieren entrenamiento para tareas multi-paso, aunque no hay documentación que lo confirme.
- Compatibilidad con el ecosistema `llama.cpp`: los ejemplos de la model card usan `llama-cli` y `llama-mtmd-cli` con `--jinja`, lo que habilita plantillas de chat y, previsiblemente, tool calling.
- Endpoint compatible con APIs de chat (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de razonamiento: no disponible.

## Casos de uso

- Asistente multimodal local en escritorio: ejecutar `llama-mtmd-cli` con el `mmproj` BF16 y el Q4_K_M para describir capturas de pantalla o fotografías sin enviar datos a un servicio externo.
- Automatización de agentes en un portátil o estación de trabajo: el nombre `Ornith-agent` y el tamaño ~9B lo hacen viable para bucles de llamada a herramientas con contexto moderado, siempre que se valide la calidad de tool calling.
- Procesamiento de documentos con OCR asistido: pasar imágenes de páginas a `llama-mtmd-cli` para extraer resúmenes o tablas, aprovechando la cuantización Q4_K_M para caber en GPUs de consumo.
- Chat de soporte técnico autoalojado: servir el modelo mediante el servidor de `llama.cpp` (compatible con endpoints), con la plantilla Jinja para mantener formato de conversación multi-turno.
- Base para un asistente de código en entornos aislados: si el modelo hereda las capacidades de código de Qwen 3.5, puede usarse con `llama-cli --jinja` para completar fragmentos en un editor sin conexión.
- Pruebas de concepto de visión-lenguaje en investigación: comparar la salida de Q4_K_M frente a Q8_0 en tareas de descripción de imágenes para estimar la degradación por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para Q4_K_M y aproximadamente 9,5-10 GB para Q8_0 (cálculo a partir del tamaño en disco y la sobrecarga habitual de KV cache; no confirmado por el autor).
- El proyector multimodal `mmproj` BF16 añade una carga adicional (no cuantificada, pero de menor entidad que el decodificador).
- GPU recomendadas: RTX 3060 12 GB o superior para Q8_0; RTX 4060 Ti 16 GB o RTX 4090 para dejar margen de contexto; A100 40 GB y H100 para uso simultáneo de varios usuarios.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más para Q8_0, y en GPUs con 8 GB para Q4_K_M (con contexto reducido).
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-mtmd-cli`, `llama-server`), derivados como Ollama tras importar el GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-epoch-1 | ~8,95B | no disponible | no disponible | GGUF | Hugging Face (0 descargas) |
| Qwen 3.5 (modelo base de la familia) | no disponible | no disponible | no disponible | safetensors, GGUF | no disponible en la información proporcionada |
| Alternativas de ~9B (p. ej. Llama 3.1 8B) | no disponible | no disponible | no disponible | GGUF, safetensors | no disponible en la información proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría; los modelos de referencia no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no es posible confirmar el uso comercial ni las condiciones de redistribución. Debe consultarse al autor antes de cualquier despliegue productivo.
- Idiomas no declarados: no consta oficialmente el soporte de castellano u otros idiomas, aunque la familia Qwen suele ser multilingüe.
- Ausencia de benchmarks: no hay evidencia pública de calidad en MMLU, HumanEval, GSM8K ni tareas visuales.
- Repositorio recién creado (28/12/2026) con 0 descargas y 0 likes: no existe validación de la comunidad sobre la fidelidad de la conversión a GGUF.
- El nombre "agent" implica expectativas de tool calling y razonamiento multi-paso que no están documentadas ni verificadas.
- Riesgo de alucinación y sesgos: no disponible por falta de evaluación publicada.
- La cuantización Q4_K_M reduce la precisión respecto a BF16, especialmente en tareas visuales y de código; se recomienda Q8_0 cuando la VRAM lo permita.
- No consta que el modelo haya sido revisado para contenido sensible, compliance regulatorio (EU AI Act) ni seguridad de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/usernamebetter/ornith-epoch-1
- Unsloth (herramienta de conversión GGUF): https://github.com/unslothai/unsloth
- Ficheros de pesos: `Ornith-agent-epoch1.Q4_K_M.gguf`, `Ornith-agent-epoch1.Q8_0.gguf`, `mmproj-Ornith-agent-epoch1.BF16.gguf` (incluidos en el repositorio)
