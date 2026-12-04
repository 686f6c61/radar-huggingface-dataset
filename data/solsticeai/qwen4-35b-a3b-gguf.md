# SolsticeAI/Qwen4-35B-A3B-GGUF

## Resumen

SolsticeAI/Qwen4-35B-A3B-GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) atribuido a la familia Qwen4, con 35B de parametros denominados "activos" en su nomenclatura y 56.376.690.560 parametros totales segun los metadatos de safetensors del repositorio. El nombre sigue la convencion habitual de Qwen para modelos MoE (tamano total - tamano activo), aunque la discrepancia entre la etiqueta "35B-A3B" y los 56,4B totales reales conviene tenerla en cuenta al planificar el despliegue. El repositorio lo publica el usuario SolsticeAI, no el equipo oficial de Qwen, por lo que se trata de una redistribucion o conversion de terceros.

El modelo se distribuye exclusivamente en formato GGUF, lo que lo orienta a inferencia local y a despliegues con llama.cpp, Ollama o servidores compatibles con la API de endpoints. El repositorio tiene un tamano de 263,7 GB, coherente con multiples niveles de cuantizacion de un modelo de ~56B parametros. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

La relevancia de esta ficha es limitada por la escasez de informacion verificable: no hay model card publica con detalles de entrenamiento, licencia, idiomas ni benchmarks, y el contador de descargas es cero en el momento de la consulta. Cualquier evaluacion en produccion deberia hacerse con cautela y validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun la nomenclatura "A3B" del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 (56,4B) segun safetensors |
| Parametros activos | 3B segun la nomenclatura del nombre del modelo (no verificado de forma independiente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles; el repo de 263,7 GB sugiere varias variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La unica informacion estructural disponible proviene del nombre del modelo: "35B-A3B" indica, siguiendo la convencion de la familia Qwen, un modelo MoE con aproximadamente 35B de parametros totales y 3B activos por token. Sin embargo, los metadatos de safetensors declaran 56,4B parametros totales, lo que introduce una discrepancia que no puede resolverse con la informacion proporcionada. Es posible que el nombre herede la etiqueta de un modelo base distinto o que la conversion a GGUF haya consolidado tensores de forma que altere el recuento, pero no hay documentacion que lo confirme.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa, enrutamiento de expertos concreto). Tampoco se documenta el proceso de cuantizacion aplicado por SolsticeAI ni la herramienta utilizada (llama.cpp, imatrix u otras). Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio sugiere un ajuste orientado a dialogo, aunque no hay model card que lo detalle.
- Razonamiento y codigo: previsiblemente heredadas del modelo base Qwen4, pero sin verificacion documental.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con llama.cpp u Ollama: el formato GGUF y la disponibilidad de cuantizaciones permiten ejecutar el modelo en hardware de gama alta sin GPU de datacenter, siempre que se seleccione un nivel de cuantizacion adecuado a la VRAM disponible.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" y la compatibilidad con endpoints sugieren su uso en entornos de desarrollo para validar flujos de dialogo antes de migrar a un modelo con documentacion oficial.
- Evaluacion comparativa interna: util para equipos que ya trabajan con la familia Qwen y quieren medir el impacto de una cuantizacion GGUF frente al modelo original en tareas propias.
- Inferencia en servidores compatibles con la API de endpoints: permite integrarlo en stacks que ya hablan el protocolo de OpenAI sin cambios de codigo en el cliente.
- Experimentacion con arquitecturas MoE: el bajo numero de parametros activos (3B) frente a los totales permite estudiar el comportamiento de modelos dispersos en hardware modesto, si bien la falta de documentacion limita el analisis riguroso.
- Pruebas de concepto en entornos con requisitos de acceso controlado: al ser un repo gated, encaja en organizaciones que necesitan trazabilidad sobre quien descarga los pesos, aunque la licencia no este clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 56,4B parametros totales, una cuantizacion Q4_K_M requeriria del orden de 32-36 GB, Q5_K_M en torno a 40-42 GB y Q8_0 cerca de 60 GB. Para FP16 serian necesarios aproximadamente 113 GB. Estas cifras son estimaciones basadas en el recuento de parametros y no en mediciones del repositorio.
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) solo admitiria cuantizaciones muy agresivas (Q2/Q3) con perdida notable de calidad, o descarga parcial a CPU.
- Cabe en consumer GPU: parcialmente. En RTX 4090 o RTX 3090 (24 GB) solo con cuantizaciones de 2-3 bits o con offloading a RAM; en configuraciones multi-GPU consumer (2x24 GB) podria alojarse Q4.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de endpoints (el tag "endpoints_compatible" lo indica), y potencialmente vLLM si existe soporte GGUF, aunque este extremo no esta confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-GGUF | 56,4B (segun safetensors) | 3B (segun nombre) | no disponible | no disponible | GGUF |
| Qwen3-30B-A3B (referencia de la familia) | ~30B | ~3B | 32K-128K segun variante | Apache 2.0 en la mayoria de variantes | safetensors, GGUF |
| Mixtral 8x7B | ~47B | ~13B | 32K | Apache 2.0 | safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos verificados de rendimiento del modelo de SolsticeAI, y la referencia a Qwen3-30B-A3B se incluye por proximidad de nomenclatura, no porque exista confirmacion de que sea el modelo base. La licencia del modelo evaluado no esta declarada, lo que impide comparar condiciones de uso comercial con las alternativas.

## Limitaciones y advertencias

- Discrepancia entre el nombre ("35B") y los parametros reales (56,4B): planificar el hardware con el dato de safetensors, no con la etiqueta.
- Ausencia total de model card: no hay informacion sobre entrenamiento, datos, alineacion ni evaluaciones, lo que impide auditar sesgos o calidad.
- Licencia no declarada: no se puede asumir uso comercial permitido; verificar antes de cualquier despliegue en produccion.
- Repositorio de terceros (SolsticeAI) y no oficial de Qwen: no hay garantia de que la conversion GGUF sea fiel al modelo original.
- Acceso gated: requiere aceptar condiciones y puede limitar la automatizacion de descargas en CI/CD.
- Cero descargas y un solo "like" en el momento de la consulta: sin comunidad que valide el comportamiento real del modelo.
- Riesgo de alucinacion y sesgos: no evaluables sin benchmarks ni documentacion; asumir los riesgos habituales de un modelo sin alineacion documentada.
- Idiomas y contexto desconocidos: no planificar casos de uso multilingues o de contexto largo sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Documentacion de llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Familia Qwen en Hugging Face (referencia): https://huggingface.co/Qwen
