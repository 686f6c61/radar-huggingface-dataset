# SLT-AI/SLT-NANO-CODE-1M-GGUF

## Resumen

SLT-NANO-CODE-1M-GGUF es la coleccion de cuantizaciones GGUF del modelo SLT-NANO-CODE-1M, un modelo de lenguaje de escala extrema (984.864 parametros, menos de un millon) desarrollado por SLT-AI y orientado exclusivamente a la autocompletado de codigo Python en modalidad de continuacion de texto (base completion). Se distribuye como ficheros GGUF listos para `llama.cpp`, con seis niveles de cuantizacion que van de Q4_K_M (745,7 KB) a F16 (1,91 MB).

El modelo emplea la arquitectura `LlamaForCausalLM` con configuracion interna `deep_9l` y un tokenizador ByteLevel BPE con `vocab_size=1024`. Su relevancia es fundamentalmente experimental y didactica: demuestra hasta donde se puede comprimir un modelo de codigo y como se comporta la cuantizacion K-quant de `llama.cpp` cuando `hidden_size=96`, muy por debajo del umbral de 256 que exige el formato. No esta pensado para uso en produccion real, sino como referencia minimalista, ejercicio de despliegue en entornos con recursos minimos o banco de pruebas para pipeline de cuantizacion.

Las etiquetas del Hub lo declaran compatible con endpoints y con licencia Apache 2.0. El repositorio no tiene descargas ni likes en el momento de redactar esta ficha y se creo el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal tipo Llama), configuracion interna `deep_9l` |
| Parametros totales | 984.864 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | codigo (Python; etiqueta `code`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponibles los del modelo base en safetensors segun el repositorio de origen) |

Tamano de los ficheros publicados:

| Fichero | Cuantizacion | Tamano |
|---|---|---|
| `SLT-NANO-CODE-1M-Q4_K_M.gguf` | Q4_K_M | 745,7 KB |
| `SLT-NANO-CODE-1M-Q5_K_S.gguf` | Q5_K_S | 776,7 KB |
| `SLT-NANO-CODE-1M-Q5_K_M.gguf` | Q5_K_M | 797,3 KB |
| `SLT-NANO-CODE-1M-Q6_K.gguf` | Q6_K | 1007,8 KB |
| `SLT-NANO-CODE-1M-Q8_0.gguf` | Q8_0 | 1,04 MB |
| `SLT-NANO-CODE-1M-F16.gguf` | F16 | 1,91 MB |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de arquitectura Llama (`LlamaForCausalLM`) con `hidden_size=96`, identificador de configuracion `deep_9l` (segun la model card) y un tokenizador ByteLevel BPE de vocabulario reducido (`vocab_size=1024`). Con menos de un millon de parametros, el numero de capas y cabezas de atencion no se detalla en la informacion proporcionada.

El entrenamiento se limita a **continuacion de codigo Python** en modo base completion, sin plantilla de chat ni formato instruct. No se documentan en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales mas alla de las propias de la arquitectura Llama.

Respecto a la cuantizacion, la model card detalla un comportamiento relevante de `llama-quantize`: con `hidden_size=96` (menor que 256), los K-quants se aplican solo a matrices cuya anchura de fila es multiplo de 256 (`down_proj`), mientras que el resto de matrices se degradan automaticamente a cuantizacion block-32 (Q4_0/Q5_0/Q8_0) o a F16. Por ello, el autor recomienda Q8_0 o F16 para obtener la mejor calidad en modelos de escala ~1M.

## Capacidades

- Autocompletado de codigo Python en modo continuacion de texto (base completion), sin plantilla de chat.
- Generacion de fragmentos o lineas de codigo a partir de un prefijo (por ejemplo, `def add(a, b):`).
- Generacion de texto corto dentro del contexto de codigo Python.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues: el idioma declarado es unicamente `code`.
- No dispone de vision, audio ni modo de razonamiento (etiquetas think).
- Ejecutable directamente con `llama.cpp` (CLI y compatible con endpoints).

## Casos de uso

- **Completado asistido en editores minimalistas**: integrar el GGUF via la libreria de `llama.cpp` en un editor o plugin para sugerir continuaciones de lineas Python con generaciones de 32-48 tokens y temperatura 0,0-0,3. Es adecuado por su tamano inferior a 2 MB y su baja huella de memoria.
- **Bancos de pruebas de cuantizacion**: comparar el impacto de Q4_K_M frente a Q8_0 o F16 sobre una misma tarea de generacion, dado que el autor proporciona las seis variantes y explica las limitaciones de K-quant en `hidden_size=96`.
- **Despliegue en entornos con recursos extremadamente limitados**: microcontroladores, Raspberry Pi, contenedores de 1 MB o entornos educativos donde no se puede cargar ni un modelo de 100 millones de parametros.
- **Docencia sobre tokenizacion BPE**: el vocabulario de 1024 tokens y la generacion byte-level permiten ilustrar como se tokeniza y descompone codigo Python en piezas pequenas.
- **Pruebas de pipeline con `llama.cpp` y endpoints compatibles**: util para validar que un servidor compatible con la API de OpenAI acepta peticiones y devuelve completions sin coste de memoria ni latencia.
- **Generacion de plantillas de codigo repetitivo**: con prefijos muy estructurados (por ejemplo, cabeceras de funcion o imports) puede producir lineas concretas cuando la temperatura es baja y la longitud de generacion no supera 48 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: inferior a 10 MB en cualquiera de las cuantizaciones (F16 ocupa 1,91 MB, Q8_0 1,04 MB, Q4_K_M 745,7 KB), mas el overhead del runtime de `llama.cpp`.
- **GPU recomendadas**: no requiere GPU; funciona en CPU. Cabe en cualquier GPU consumer (RTX 4090, RTX 3090, incluso GPUs integradas) y en CPUs modestas.
- **Cabe en consumer GPU**: si, en cualquiera, aunque no es necesario.
- **Opciones de despliegue**: `llama.cpp` (CLI y libreria), servidor HTTP de `llama.cpp` expone endpoints compatibles; el Hub lo marca como `endpoints_compatible`. No se documentan soporte de vLLM, TGI ni Ollama.
- **Latencia y throughput estimados**: no disponibles; por el tamano (< 1M parametros) se espera una latencia sub-milisegundo en CPU, pero no hay cifras publicadas.

Ejemplo de ejecucion de la model card:

```bash
llama-cli -m SLT-NANO-CODE-1M-Q8_0.gguf -p "def add(a, b):\n" -n 48 --temp 0.2 --top-p 0.9 --repeat-penalty 1.05
```

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para esta ficha ni de modelos de la misma escala (por debajo de 1M parametros) con metricas verificables en la informacion proporcionada. Se puede senalar unicamente que herramientas como `llama.cpp` y cuantizaciones del mismo formato se aplican a modelos de tamano muy superior (por ejemplo, familias de 1B a 70B parametros), por lo que las cifras de rendimiento no son comparables.

## Limitaciones y advertencias

- **Base completion sin chat**: el modelo no soporta plantilla de chat ni instrucciones conversacionales; solo predice continuacion de codigo Python.
- **Riesgo elevado de alucinacion y repeticiones**: el autor advierte que conviene limitar la generacion a 32-48 tokens y la temperatura a 0,0-0,3; fuera de ese rango aparecen repeticiones.
- **Capacidad muy limitada**: con 984.864 parametros y vocabulario de 1024 tokens, el modelo no puede resolver tareas complejas de razonamiento, matematicas ni generacion de codigo extenso.
- **Sesgos conocidos**: no disponibles; no se documenta analisis de sesgos.
- **Solo Python segun la model card**: aunque la etiqueta de idioma es `code`, el autor indica que se entreno solo para continuacion de Python.
- **Cuantizacion sub-optima por diseno**: con `hidden_size=96`, los K-quants solo se aplican a `down_proj`; el resto de matrices cae a block-32 o F16. Se recomienda Q8_0 o F16 para mejor calidad.
- **Licencia**: Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales del dataset de entrenamiento.
- **Advertencia de produccion**: no es un modelo apto para produccion; su uso razonable es didactico, experimental o como prueba de pipeline.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/SLT-AI/SLT-NANO-CODE-1M-GGUF
- Modelo base: https://huggingface.co/SLT-AI/SLT-NANO-CODE-1M
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
