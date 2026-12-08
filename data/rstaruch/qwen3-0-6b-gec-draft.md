# rstaruch/qwen3-0.6b-gec-draft

## Resumen

qwen3-0.6b-gec-draft es un ajuste fino completo (full finetune) del modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario rstaruch, especializado en corrección gramatical y de errores lingüísticos (grammatical error correction, GEC) en textos en ucraniano, alemán e inglés. Con 596 millones de parámetros, el modelo resuelve una tarea acotada y concreta: recibir un texto con errores y devolver únicamente la versión corregida, sin explicaciones ni texto adicional.

Su particularidad principal es que no se concibió como modelo de propósito general, sino como modelo borrador (draft model) para decodificación especulativa estándar junto a rstaruch/qwen3-8b-gec, un modelo mayor del mismo autor. En ese papel, el modelo pequeño propone tokens que el modelo grande verifica, acelerando la inferencia sin alterar la salida final. Es relevante ahora por dos motivos: la corrección gramatical multilingüe sigue siendo una necesidad práctica en herramientas de edición y publicación, y la decodificación especulativa se ha consolidado como técnica estándar para reducir latencia en despliegues de producción.

El modelo hereda la arquitectura transformer de Qwen3-0.6B, se distribuye en safetensors y está pensado para servirse con vLLM con decodificación greedy (temperature=0) y thinking desactivado. Su licencia CC BY-NC 4.0 restringe el uso comercial, lo que condiciona su adopción fuera del ámbito de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; la del modelo base Qwen3-0.6B no se detalla en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | ucraniano (uk), aleman (de), ingles (en) |
| Licencia | CC BY-NC 4.0 (uso no comercial); el modelo base Qwen/Qwen3-0.6B conserva Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parámetros. No se trata de un MoE ni de una arquitectura híbrida: es un modelo pequeño y denso, lo que explica su idoneidad como borrador en decodificación especulativa, donde el coste por token propuesto debe ser bajo. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron fases de RLHF o DPO; esa información no está disponible.

La innovación destacable no está en el entrenamiento en sí, sino en el uso previsto: el modelo se entrena específicamente como draft model para decodificación especulativa estándar con rstaruch/qwen3-8b-gec. La corrección gramatical es una tarea con alta predecibilidad local (muchos tokens corregidos coinciden con los del texto original), lo que favorece que un modelo pequeño acierte las propuestas y el modelo grande solo tenga que verificar, acelerando la generación. El prompt es fijo y se envía como un único mensaje de usuario con la instrucción de corregir y devolver solo el texto corregido; se usa la plantilla de chat incluida (chat_template.jinja) con thinking desactivado.

## Capacidades

- Corrección gramatical y de errores lingüísticos en ucraniano, alemán e inglés, devolviendo únicamente el texto corregido.
- Generación de texto condicionada por un prompt de instrucción fijo; no está diseñado para instrucciones libres.
- Multilingüismo limitado a los tres idiomas declarados (uk, de, en).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión ni de audio.
- Modo thinking desactivado por diseño (enable_thinking=False); la plantilla incluye etiquetas think vacías.

## Casos de uso

- Corrección de textos en herramientas de edición: el modelo recibe un párrafo con errores y devuelve la versión corregida, integrable en editores o correctores de estilo para autores que escriben en ucraniano, alemán o inglés.
- Aceleración de un corrector mayor mediante decodificación especulativa: desplegado junto a rstaruch/qwen3-8b-gec, propone tokens que el modelo de 8B verifica, reduciendo la latencia del pipeline de corrección sin cambiar la salida final.
- Preprocesado de corpus multilingües: limpieza gramatical de textos recopilados en los tres idiomas antes de usarlos en entrenamiento o análisis, con decodificación greedy para resultados deterministas.
- Corrección en flujos de publicación: revisión automática de borradores de artículos o documentación en inglés y alemán antes de su publicación, con salida directa del texto corregido sin explicaciones.
- Localización y control de calidad de traducciones: verificación de la gramática de textos traducidos al ucraniano o al alemán, donde los errores de concordancia y caso son frecuentes.
- Investigación en GEC y decodificación especulativa: modelo pequeño y de licencia no comercial útil como baseline o como borrador en experimentos académicos sobre corrección gramatical y aceleración de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los 596 millones de parámetros ocupan aproximadamente 1,2 GB de pesos; con overhead de activaciones y caché KV, un despliegue típico requiere del orden de 2 a 4 GB de VRAM, aunque no se documentan medidas oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: vLLM es la opción documentada por el autor (vllm serve con reasoning-parser qwen3 y enable_thinking=false); también es compatible con text-generation-inference y con transformers. No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 0,6B, la latencia por token es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rstaruch/qwen3-0.6b-gec-draft | 596 M | no disponible | GEC (uk, de, en) + draft para decodificacion especulativa | CC BY-NC 4.0 | Hugging Face |
| rstaruch/qwen3-8b-gec | no disponible en la informacion proporcionada | no disponible | GEC (uk, de, en) | no disponible en la informacion proporcionada | Hugging Face |
| Qwen/Qwen3-0.6B | 596 M | no disponible en la informacion proporcionada | Generacion de texto general | Apache-2.0 | Hugging Face |

La comparación con alternativas de GEC de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: no se permite el uso comercial; cualquier despliegue en producto requiere autorización o un modelo con licencia permisiva.
- El modelo base Qwen/Qwen3-0.6B está bajo Apache-2.0, pero el ajuste fino cambia la licencia del modelo derivado.
- Es un modelo de 0,6B parámetros: su capacidad de razonamiento y de manejar instrucciones complejas es limitada; está pensado para una tarea acotada con prompt fijo.
- Riesgo de alucinación y de reescritura no solicitada: al devolver solo texto corregido, puede introducir cambios que alteren el significado original; conviene validar en producción.
- Cobertura lingüística restringida a ucraniano, alemán e inglés; no se garantiza comportamiento en otros idiomas.
- No se documentan sesgos conocidos ni evaluación de sesgos; al ser un ajuste sobre Qwen3-0.6B, puede heredar sesgos del modelo base.
- La model card advierte de usar decodificación greedy (temperature=0), ya que generation_config.json conserva los valores de muestreo del modelo base; usar muestreo puede degradar la calidad.
- Requiere thinking desactivado y la plantilla de chat incluida; un uso incorrecto de la plantilla puede producir salidas mal formadas.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar el tamaño de los textos a corregir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rstaruch/qwen3-0.6b-gec-draft
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo mayor para decodificacion especulativa: https://huggingface.co/rstaruch/qwen3-8b-gec
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia Apache-2.0 del modelo base: https://www.apache.org/licenses/LICENSE-2.0/
