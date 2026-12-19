# YuCollection/Muse-Glimmer-30B-assistant-BF16

## Resumen

Muse Glimmer 30B es un modelo de lenguaje causal denso de aproximadamente 29.600 millones de parametros con un codificador de percepcion visual dedicado (ViT-G/14 de unos 1.800 millones de parametros), desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026 bajo licencia Apache 2.0. Esta destilado de Muse Spark y esta disenado especificamente para tareas agenticas autonomas ejecutadas en hardware de consumo, sin depender de infraestructura en la nube ni de acceso a red.

El modelo combina razonamiento multi-paso, uso fiable de herramientas, comprension multimodal (texto e imagen intercalados) y recuperacion ante fallos en un unico modelo. Su ventana de contexto supera los 131.072 tokens y su tokenizador cubre 202.048 entradas (200.000 tokens BPE mas 2.048 especiales). La ficha que nos ocupa, `YuCollection/Muse-Glimmer-30B-assistant-BF16`, es una publicacion de terceros en formato BF16 (safetensors) de 5,1 GB de repositorio, con 2.555.985.152 parametros declarados en los metadatos del Hub, lo que no coincide con los ~29,6B del modelo completo descrito en la model card.

La relevancia actual del modelo radica en su estrategia de despliegue local: cuantizacion a 4 bits que reduce el modelo de lenguaje por debajo de 20 GB, acompanada de un modelo "drafter" basado en DFlash (difusion por bloques) que predice bloques de 16 tokens en un unico forward pass y permite decodificacion especulativa con calidad de salida identica a la generacion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo codificador visual); el repo de esta ficha declara 2.555.985.152 en metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | BF16 (esta publicacion); K-Quant-Dynamic y K-Quant-17GB en la release oficial |
| Idiomas soportados | Mas de 100 idiomas segun la model card; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (esta publicacion); GGUF no disponible |

Detalles adicionales de arquitectura del modelo de lenguaje: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuertas (gated attention), 32 cabezas de query y 2 de KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, codificacion posicional RoPE (theta = 500.000) solo en capas locales. Vocabulario de 202.048 entradas (200.000 BPE + 2.048 especiales). Maximo de 4.096 tokens visuales por imagen. Modalidades: entrada texto + imagen, salida texto. Fecha de corte de conocimiento: 4 de enero de 2026.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un codificador de percepcion acoplado. La atencion alterna tres capas locales por cada capa global, con ventana deslizante de 2048 tokens, lo que reduce el coste computacional en secuencias largas manteniendo acceso global periodico. El codificador visual es un ViT-G/14 de 50 capas, anchura 1536 y patch size 14, con unos 1.800 millones de parametros.

Los datos de entrenamiento proceden de contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La model card no especifica el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. Si se documenta que el modelo esta destilado de Muse Spark.

La innovacion tecnica mas destacable es la decodificacion especulativa mediante DFlash, un modelo auxiliar de difusion por bloques de 5 capas, tamano de bloque 16, atencion de ventana deslizante 2048 en todas las capas, 32 cabezas de query y 8 de KV (GQA), longitud de secuencia 131.072 y capas de caracteristicas ocultas uniformes sobre las capas {1, 13, 25, 37, 49} de las 52 del modelo objetivo. El drafter propone bloques completos de 16 tokens en un forward pass y el modelo principal verifica las propuestas en paralelo. Se distribuyen versiones cuantizadas del drafter para reducir su huella de memoria.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre horizontes largos, manteniendo planes coherentes en flujos de trabajo extendidos.
- Comprension multimodal de entrada: acepta texto e imagenes intercalados mediante el codificador de percepcion, hasta 4.096 tokens visuales por imagen (capturas de pantalla, graficos, documentos).
- Uso fiable de herramientas (tool calling / function calling) con esquemas precisos a lo largo de flujos extensos.
- Ejecucion de agentes: compatibilidad con OpenClaw, Hermes Agent y otros patrones de orquestacion agentica.
- Recuperacion ante fallos: cuando una llamada a herramienta falla o devuelve un resultado inesperado, el modelo diagnostica el error y reintenta en lugar de detenerse.
- Esfuerzo de razonamiento controlable: distintos niveles de intensidad de razonamiento para equilibrar calidad y velocidad.
- Multilingue: entrenado con datos de mas de 100 idiomas.
- Decodificacion especulativa integrada mediante el drafter DFlash para acelerar la generacion.
- No se documentan capacidades de audio ni de salida multimodal (la salida es solo texto).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite adjuntar historiales completos e imagenes de capturas o documentos del cliente y resolver incidencias sin perder el hilo.
- Agentes autonomos de escritorio y navegador: al aceptar imagenes intercaladas con texto, puede interpretar capturas de pantalla y graficos para decidir acciones, con compatibilidad con OpenClaw y Hermes Agent.
- Generacion y depuracion de codigo en pipelines: el soporte de tool calling con esquemas precisos y la recuperacion ante fallos lo hacen adecuado para integrarse en flujos de CI/CD donde el modelo invoca herramientas, lee errores y reintenta.
- Automatizacion de tareas de investigacion (DeepSearch QA, MCP-Atlas): el razonamiento multi-paso y el uso de herramientas permiten encadenar busquedas, lectura de documentos y sintesis final.
- Analisis de documentos con imagenes: extraccion de informacion de tablas, graficos y PDFs escaneados combinando el codificador visual con razonamiento textual.
- Despliegue local en estaciones de trabajo: con cuantizacion K-Quant-17GB cabe en 24 GB de VRAM y con K-Quant-Dynamic en 32 GB, lo que permite ejecutar agentes sin nube ni conexion de red.
- Asistentes multilingues: cobertura de mas de 100 idiomas para atencion y soporte en entornos internacionales.

## Benchmarks y rendimiento

La model card menciona evaluaciones en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no publica cifras concretas en la informacion disponible. Tampoco se han publicado resultados numericos de benchmarks en los metadatos del Hub.

| Metrica | Resultado |
|---|---|
| DeepSearch QA | No disponible |
| MCP-Atlas | No disponible |
| tau3-Bench | No disponible |
| SWE-Bench | No disponible |
| MMLU / HumanEval / GSM8K | No disponible |

El unico dato cuantitativo de rendimiento publicado es la degradacion por cuantizacion, medida como media de precision en 15 benchmarks comunes:

| Configuracion | Precision completa | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradacion | - | 0,2% | 1,0% |
| Hardware objetivo | 64 GB VRAM | 32 GB VRAM | 24 GB VRAM |

## Requisitos de hardware

- VRAM estimada: 64 GB en precision completa; 32 GB con K-Quant-Dynamic (degradacion del 0,2%); 24 GB con K-Quant-17GB (degradacion del 1,0%). La cuantizacion a 4 bits reduce el modelo de lenguaje por debajo de 20 GB, dejando margen para la cache KV, el codificador de percepcion y el drafter.
- GPU recomendadas: RTX 5090 (medida en la model card), configuraciones de 24 GB, 32 GB y 64 GB de VRAM. No se detallan modelos A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (por ejemplo RTX 4090 o RTX 5090) con K-Quant-17GB, y en 32 GB con K-Quant-Dynamic.
- Tambien validado en Apple Silicon: MacBook M4-Max y M5-Max.
- Opciones de despliegue: transformers (libreria declarada en el repo); la model card no detalla vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no se publican cifras concretas; la model card afirma que la decodificacion especulativa con DFlash acelera significativamente la generacion respecto a la generacion token a token estandar, con calidad de salida identica.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 30B | ~29,6B (denso) | 131.072+ | Apache 2.0 | Hugging Face (esta publicacion BF16) |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La publicacion `YuCollection/Muse-Glimmer-30B-assistant-BF16` es de terceros y declara 2.555.985.152 parametros en metadatos del Hub, muy por debajo de los ~29,6B del modelo completo; conviene verificar la integridad de los pesos antes de usarla en produccion.
- La model card no especifica el numero de tokens de entrenamiento ni detalles de RLHF/DPO, lo que limita la evaluacion de sesgos y de comportamiento alineado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como en todo modelo generativo, las salidas deben verificarse en tareas criticas.
- La lista concreta de idiomas soportados no esta disponible, solo la afirmacion de mas de 100 idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales de los datos de entrenamiento ni de los pesos destilados de Muse Spark.
- El rendimiento en tareas agenticas depende del scaffold (OpenClaw, Hermes Agent u otros) y de la calidad de los esquemas de herramientas proporcionados.
- La cuantizacion K-Quant-17GB introduce una degradacion media del 1,0% en 15 benchmarks, aceptable en general pero a considerar en tareas de precision.
- No se documentan capacidades de audio ni salida multimodal; la salida es exclusivamente texto.
- Los tags del repo incluyen `feature-extraction` ademas de `image-text-to-text`, lo que puede indicar un uso previsto como extractor de caracteristicas; conviene revisar la configuracion antes de desplegarlo como modelo generativo.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/YuCollection/Muse-Glimmer-30B-assistant-BF16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Referencia adicional citada en los tags: https://arxiv.org/abs/2610.24628
