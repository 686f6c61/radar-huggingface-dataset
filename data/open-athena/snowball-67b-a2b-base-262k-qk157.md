# open-athena/snowball-67b-a2b-base-262k-qk157

## Resumen

Snowball 67B-A2B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por open-athena dentro del ecosistema Marin. Se trata de un checkpoint base (sin ajuste de instrucciones) exportado en BF16 en el paso 157.000 de un experimento de comparación de contexto largo, en el que se extendió la ventana de contexto hasta 262.144 tokens durante los últimos mil pasos de entrenamiento con un factor de escalado de atención QK de 1,57.

El modelo cuenta con 67.078.882.816 parámetros totales y aproximadamente 2.000 millones de parámetros activos por token, distribuidos en 26 capas con 256 expertos y cuatro expertos seleccionados por token. El vocabulario es de 128.256 tokens. Su relevancia actual reside en que documenta de forma abierta el efecto de extender el contexto de un MoE de gran tamaño mediante ajustes de QK, un área con pocos checkpoints públicos verificables.

Al ser un modelo base, no está pensado para seguir instrucciones ni para conversación directa: debe utilizarse mediante completado de texto. Además, requiere el fork de vLLM mantenido por Marin para registrar la arquitectura `GrugMoeForCausalLM`, lo que condiciona su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GrugMoeForCausalLM / grug_moe), 26 capas, 256 expertos, 4 activos por token |
| Parametros totales | 67.078.882.816 |
| Parametros activos | Aproximadamente 2.000 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (solo se publica exportacion BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (BF16) |
| Cabezas KV | 5 |
| Vocabulario | 128.256 tokens |
| Factor QK | 1,57 |
| Tamano del repositorio | 134,2 GB |
| Paso de entrenamiento | 157.000 |
| Libreria de inferencia | vLLM (fork de Marin) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 26 capas, 256 expertos y enrutamiento de cuatro expertos por token, lo que da un ratio de activación muy bajo (aproximadamente 2B de 67B parámetros). Dispone de cinco cabezas KV, un detalle que condiciona la estrategia de paralelismo: la configuración de servicio documentada usa ocho GPU H100 con paralelismo tensorial 1, paralelismo de datos 8 y paralelismo de expertos.

El entrenamiento corresponde al paso 157.000 del experimento de comparación de contexto largo de Marin. Entre los pasos 156.000 y 157.000 se extendió la ventana de contexto hasta 262.144 tokens aplicando un factor de escalado QK de 1,57, manteniendo sin cambios el muestreo de documentos de contexto largo. El exportador aplica los sesgos pendientes del router QB antes de la conversión y excluye el estado del optimizador. No se documenta en la información disponible el volumen total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al ser un modelo base, no se espera ajuste por preferencias.

## Capacidades

- Generación de texto por completado, sin plantilla de instrucciones efectiva: la plantilla de chat incluida en el tokenizador no indica ajuste de instrucciones.
- Procesamiento de contextos muy largos de hasta 262.144 tokens, útil para documentos extensos y tareas de recuperación en contexto.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso nativo.
- No se documenta modo de razonamiento explícito, visión ni audio.
- Capacidad de código y matemáticas no verificada en la información disponible.

## Casos de uso

- Análisis de documentación técnica extensa: con 262.144 tokens de contexto, el modelo puede procesar manuales completos o bases de código de gran tamaño en una sola pasada y generar resúmenes o continuaciones coherentes con el material completo.
- Investigación sobre contexto largo: sirve como checkpoint de referencia para estudiar el efecto del factor QK (1,57 frente a 1,75) en tareas de recuperación y comprensión de documentos largos.
- Generación de texto asistida en dominios técnicos: al ser un modelo base, encaja en pipelines de completado donde se proporciona un prefijo de contexto y se espera continuación, por ejemplo en documentación interna o borradores técnicos.
- Evaluación comparativa de arquitecturas MoE: su ratio de activación de 2B sobre 67B permite medir el equilibrio entre coste de inferencia y calidad frente a modelos densos del mismo tamaño.
- Base para ajuste fino posterior: al publicarse en BF16 con manifiesto de exportación y sumas de verificación, es un punto de partida adecuado para SFT o DPO en tareas específicas de inglés.
- Experimentación en infraestructura de servicio: el checkpoint valida la integración de `GrugMoeForCausalLM` en el fork de vLLM de Marin, por lo que resulta útil para probar configuraciones de paralelismo de expertos en clústeres de ocho H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que esta subida valida nombres de tensores, dtype BF16, configuración, tamaños y sumas de verificación SHA-256, pero que no se ha ejecutado ninguna prueba nueva de generación ni de paridad numérica para este checkpoint.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 134 GB solo para pesos, más memoria para caché KV y activaciones; se recomienda un mínimo de 8 GPU de 80 GB.
- Configuración de referencia: ocho H100, paralelismo tensorial 1, paralelismo de datos 8 y paralelismo de expertos, condicionado por las cinco cabezas KV.
- GPU consumer: no cabe en GPU de consumo en BF16. No se documentan cuantizaciones GGUF ni versiones INT4/INT8, por lo que no puede confirmarse su viabilidad en RTX 4090 o similares.
- Opciones de despliegue: exclusivamente el fork de vLLM de Marin, que registra la arquitectura `GrugMoeForCausalLM` / `grug_moe`. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball 67B-A2B | 67,1B | ~2B | 262.144 | openmdw-1.1 | Hugging Face, requiere fork de vLLM |
| Modelos MoE abiertos de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones verificadas de modelos alternativos de la misma categoría, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no debe usarse directamente en aplicaciones conversacionales sin un ajuste posterior.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está verificado y probablemente sea deficiente.
- Riesgo de alucinación inherente a un modelo base entrenado principalmente para completado de texto.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad en la información disponible.
- Licencia openmdw-1.1: deben revisarse sus términos antes de un uso comercial; la model card no detalla restricciones específicas más allá de la obligación de cumplir la legislación aplicable.
- Dependencia de infraestructura: requiere un fork específico de vLLM y una configuración de ocho H100, lo que limita su portabilidad.
- Validación limitada: no se ha ejecutado prueba de paridad numérica ni de generación para esta subida concreta.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni de menor precisión que faciliten el despliegue en hardware reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk157
- Issue del experimento de comparación de contexto largo: https://github.com/marin-community/marin/issues/8977
- Registro de servicio y evaluación (QK 1,57 y 1,75): https://github.com/marin-community/marin/issues/8702
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
