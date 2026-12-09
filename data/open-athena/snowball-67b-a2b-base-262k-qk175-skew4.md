# open-athena/snowball-67b-a2b-base-262k-qk175-skew4

## Resumen

Snowball 67B-A2B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el colectivo open-athena dentro del ecosistema Marin. Se trata de un checkpoint base, sin ajuste por instrucciones, exportado en BF16 a partir del paso 157.000 de un experimento de comparación de contexto largo. El modelo combina 67.078 millones de parámetros totales con aproximadamente 2.000 millones de parámetros activos por token, una relación de activación muy agresiva que busca abaratar la inferencia manteniendo una gran capacidad de almacenamiento de conocimiento.

Su rasgo diferencial es la ventana de contexto: 262.144 tokens, alcanzada mediante una fase de extensión de contexto entre los pasos 156.000 y 157.000, en la que los documentos largos se sobremuestrearon cuatro veces y se aplicó un multiplicador de escalado QK de 1,75. El modelo emplea 26 capas, 256 expertos con cuatro seleccionados por token y un vocabulario de 128.256 entradas.

Es relevante ahora porque documenta de forma pública y reproducible una receta de extensión de contexto sobre una arquitectura MoE poco convencional (GrugMoE), con manifiesto de exportación, sumas de verificación SHA-256 y un fork específico de vLLM para servirlo. No obstante, es un artefacto de investigación: solo soporta inglés, no está alineado y no se han publicado evaluaciones de rendimiento para esta exportación concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GrugMoE, clase `GrugMoeForCausalLM`), 26 capas, 256 expertos con 4 activos por token |
| Parametros totales | 67.078.882.816 (67B) |
| Parametros activos | Aproximadamente 2B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (exportacion unicamente en BF16; no se publican pesos GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (BF16), con manifiesto de exportacion y checksums SHA-256; libreria declarada vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer de 26 capas con capa MoE de 256 expertos y enrutamiento de cuatro expertos por token, implementado en la variante GrugMoE del ecosistema Marin. Cuenta con cinco cabezas KV, un detalle que condiciona el despliegue: obliga a usar paralelismo de expertos y a repartir la atencion entre dispositivos. El vocabulario es de 128.256 tokens. El checkpoint es la exportacion en BF16 del paso 157.000 de un experimento de comparacion de contexto largo, con el estado del optimizador excluido y las bias pendientes del router QB aplicadas durante la conversion.

El entrenamiento se estructura en dos fases: una fase base y una fase de extension de contexto que va del paso 156.000 al 157.000, en la que se eleva la ventana hasta 262.144 tokens. Durante esa extension los documentos largos se sobremuestrearon cuatro veces y se fijo un multiplicador QK de 1,75 (existen exportaciones de referencia con QK 1,57 y 1,75). No se documenta en la informacion disponible el volumen total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card indica explicitamente que no hay ajuste por instrucciones.

## Capacidades

- Generacion de texto por completacion: es un modelo base, pensado para continuar texto y no para seguir instrucciones conversacionales.
- Procesamiento de contexto largo: ventana de 262.144 tokens, adecuada para documentos extensos, libros completos o bases de codigo.
- Razonamiento y conocimiento factual derivados del preentrenamiento, sin garantias de alineacion.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Eficiencia de inferencia por activacion dispersa: solo unos 2B parametros se computan por token pese a los 67B totales.

## Casos de uso

- Procesamiento de documentos legales o normativos: con 262.144 tokens de contexto se puede ingerir un contrato completo o un expediente extenso en una sola pasada y generar resumenes o continuaciones sobre el texto integro, sin fragmentacion que rompa referencias cruzadas.
- Analisis de repositorios de codigo: la ventana permite incluir varios modulos y sus dependencias en el mismo prompt para tareas de completacion y documentacion de codigo, aprovechando el conocimiento de sintaxis adquirido en el preentrenamiento.
- Investigacion sobre extension de contexto: sirve como punto de comparacion reproducible frente a las exportaciones con QK 1,57 y 1,75, util para estudiar el efecto del sobremuestreo de documentos largos en la calidad.
- Generacion de texto a gran escala con coste contenido: al activar solo unos 2B parametros por token, resulta atractivo para servicios de completacion de alto volumen donde el coste por token prima sobre la alineacion.
- Base para ajuste fino posterior: al ser un checkpoint base en BF16 con manifiesto de exportacion verificado, es un punto de partida razonable para SFT o DPO orientados a tareas concretas en ingles.
- Experimentacion en infraestructura MoE: util para validar despliegues con paralelismo de expertos y tensor parallelism reducido en clusters de ocho H100, y para probar estrategias de enrutamiento.
- Analisis de literatura cientifica: la ventana larga permite cargar varios articulos y generar sintesis o continuaciones tecnicas sobre ellos, siempre con revision humana por el riesgo de alucinacion de un modelo sin alinear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala que esta subida valida nombres de tensores, dtype BF16, configuracion, tamanos y checksums SHA-256, pero que no se ha ejecutado ninguna prueba nueva de generacion ni de paridad numerica para esta exportacion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 134 GB solo para pesos, mas cache KV; el repo ocupa 134,2 GB.
- Configuracion de referencia documentada: ocho GPU H100, tensor parallelism 1, data parallelism 8 y paralelismo de expertos, condicionado por las cinco cabezas KV del modelo.
- No cabe en GPU de consumo en BF16. Seria necesario cuantizar a 4 bits (aproximadamente 34-38 GB) para acercarse a una RTX 4090 de 24 GB, lo que seguiria sin ser viable en una sola unidad; en ese caso harian falta dos o mas GPU de 24 GB, y no se publican pesos cuantizados oficiales.
- Despliegue: requiere el fork de vLLM de Marin, que registra `GrugMoeForCausalLM` / `grug_moe`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Snowball 67B-A2B | 67B | ~2B | 262.144 | OpenMDW 1.1 | Base, solo ingles, requiere fork de vLLM |
| Mixtral 8x7B | 46,7B | ~12,9B | 32.768 | Apache 2.0 | MoE con 8 expertos, ampliamente soportado |
| Qwen1.5-MoE-A2.7B | 14,3B | ~2,7B | 32.768 | Apache 2.0 (segun version) | Relacion de activacion similar, mucho menor |
| DeepSeek-V2-Lite | 15,7B | ~2,4B | 32.768 | DeepSeek License | MoE eficiente con atencion MLA |

La comparacion con estos modelos es orientativa: Snowball multiplica por ocho la ventana de contexto de sus contemporaneos y reduce los parametros activos, pero carece de alineacion, de soporte multilingue y de un ecosistema de despliegue estandar, lo que limita su uso directo en produccion.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde bien a formatos de chat ni a ordenes directas; la plantilla de chat incluida en el tokenizer no implica alineacion.
- Riesgo elevado de alucinacion y de contenido no filtrado, al no haber pasado por RLHF ni DPO.
- Sesgos desconocidos: no se documenta la composicion del corpus de entrenamiento ni procesos de mitigacion.
- Cobertura linguistica limitada al ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Sin benchmarks publicados para esta exportacion; no hay evidencia de paridad numerica con los checkpoints de referencia.
- Dependencia de un fork especifico de vLLM, lo que complica el mantenimiento y la portabilidad.
- Coste de hardware alto: ocho H100 en la configuracion documentada.
- Licencia OpenMDW 1.1: conviene revisar sus terminos antes de un uso comercial, ya que impone obligaciones de atribucion y uso responsable que no se detallan en la informacion disponible.
- Artefacto de investigacion con 27 descargas y sin validacion comunitaria; no recomendado como base de producto sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew4
- Manifiesto de exportacion: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew4/blob/main/export-manifest.json
- Licencia OpenMDW 1.1: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew4/blob/main/LICENSE
- Experimento de comparacion de contexto largo (Marin): https://github.com/marin-community/marin/issues/8977
- Registro de serving y evaluacion (Marin): https://github.com/marin-community/marin/issues/8702
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
