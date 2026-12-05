# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix

## Resumen

Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix es una distribucion cuantizada del modelo ibm-granite/granite-3.0-8b-instruct, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetado de los pesos originales de IBM en formatos de coma flotante por bloques (block-floating-point, BFP) compatibles con el runtime tt-metal y la libreria ttnn, empleando una tecnica propia denominada residual-folding.

El repositorio unifica tres variantes de precision en un unico espacio: BF16 con escala residual plegada (16,34 GB empaquetados), BFP8 con attention y MLP en bfloat8_b y el resto en bf16 (8,871 GB) y BFP4 con attention y MLP en bfloat4_b y el resto en bf16 (4,886 GB). La relevancia actual radica en que permite ejecutar un modelo instructivo de 8.000 millones de parametros sobre aceleradores Tenstorrent con perdida de calidad medida y documentada (KL medio frente a BF16), algo poco habitual en el ecosistema de cuantizacion, dominado por formatos GGUF y GPTQ orientados a GPU.

El modelo base, Granite 3.0 8B Instruct de IBM, es un transformer decoder-only denso de 8.000 millones de parametros con contexto de 128.000 tokens, entrenado para instrucciones, razonamiento, codigo y soporte multilingue, y publicado bajo licencia Apache 2.0. Esta version conserva esa licencia y anade scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py) para validar el round-trip de los pesos en hardware Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Granite 3.0 8B Instruct); pesos reempaquetados en BFP para Tensix |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (modelo base Granite 3.0); no se especifica en la model card de esta distribucion |
| Tipos de cuantizacion | BF16 con escala residual plegada; BFP8 (bfloat8_b en attention y MLP); BFP4 (bfloat4_b en attention y MLP) |
| Idiomas soportados | No disponible en la model card de esta distribucion; el modelo base Granite 3.0 soporta ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index.json y quant4.json para metadatos de formato por capa) |

## Arquitectura y entrenamiento

Esta distribucion no entrena el modelo: parte de los pesos de ibm-granite/granite-3.0-8b-instruct y aplica una cuantizacion post-entrenamiento orientada a las NPU Tensix. La tecnica clave es el residual-folding, que pliega la escala residual en los pesos BF16 para reducir el error de reconstruccion, y la conversion de las matrices de attention y MLP a formatos block-floating-point nativos de tt-metal (bfloat8_b y bfloat4_b). El resto de tensores permanece en bf16. Cada carpeta incluye un archivo quant4.json que describe el formato por capa, lo que permite al runtime ttnn reconstruir el tensor con el dtype correcto.

La model card documenta la fidelidad de cada variante mediante divergencia KL media frente a la referencia BF16, calculada sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en crudo como aplicando la plantilla de chat, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. Los valores reportados son 0,000832725213 para BF16, 0,00120 para BFP8 y 0,06716 para BFP4. El modelo base Granite 3.0 fue entrenado por IBM con un pipeline que incluye datos multilingues, codigo y matematicas, y ajuste por instrucciones; la model card de esta distribucion no detalla el dataset ni el proceso de RLHF del modelo original.

## Capacidades

- Generacion de texto instructivo: responde a instrucciones en formato chat mediante la plantilla del modelo base.
- Razonamiento y matematicas: hereda las capacidades del Granite 3.0 8B Instruct en tareas de razonamiento de varios pasos.
- Generacion de codigo: soporta tareas de programacion y explicacion de codigo del modelo base.
- Soporte multilingue: el modelo base cubre doce idiomas; la model card de esta distribucion solo valida fidelidad en ingles y coreano.
- Tool calling y function calling: disponible en el modelo base Granite 3.0 Instruct.
- Capacidades de agente: el modelo base esta disenado para flujos multi-paso y uso de herramientas.
- Ejecucion en NPU Tensix: inferencia nativa en Wormhole y Blackhole mediante tt-metal y ttnn.
- Verificacion de pesos: scripts pack_tensix.py y verify_grid.py para empaquetar y comprobar el round-trip en dispositivo.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Granite 3.0 8B Instruct en aceleradores Wormhole o Blackhole usando la variante BFP8 (8,871 GB) para equilibrar calidad y huella de memoria en entornos sin GPU NVIDIA.
- Inferencia de bajo consumo en edge: la variante BFP4 (4,886 GB) permite servir el modelo en tarjetas Tensix con memoria limitada, aceptando un KL medio de 0,06716 frente a BF16 para tareas de generacion no criticas.
- Validacion de pipelines de cuantizacion: usar verify_grid.py y pack_tensix.py para comprobar que los pesos empaquetados se reconstruyen exactamente en ttnn antes de desplegar en produccion.
- Asistente de codigo en estaciones de trabajo con NPU: integrar el modelo en editores o CLIs aprovechando las capacidades de generacion de codigo del modelo base y la latencia de una NPU local.
- Procesamiento de documentos largos: con el contexto de 128.000 tokens del modelo base, resumir o extraer informacion de contratos y articulos en un solo paso, siempre que el runtime Tensix soporte esa longitud.
- Chat multilingue en ingles y coreano: escenarios donde la fidelidad de cuantizacion esta medida y documentada para esos dos idiomas, con la plantilla de chat aplicada.
- Investigacion en formatos block-floating-point: comparar el impacto de BFP4 y BFP8 frente a BF16 en la misma arquitectura usando las metricas KL publicadas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo reporta fidelidad de cuantizacion medida como divergencia KL media frente a BF16:

| Variante | Tamano empaquetado (GB) | KL medio a BF16 | Cobertura de la medicion |
|---|---|---|---|
| BF16 (residual folding) | 16,34 | 0,000832725213 | 16.248 posiciones, ingles y coreano, crudo y chat |
| BFP8 | 8,871 | 0,00120 | 16.248 posiciones, ingles y coreano, crudo y chat |
| BFP4 | 4,886 | 0,06716 | 16.248 posiciones, ingles y coreano, crudo y chat |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: la variante BFP8 requiere unos 8,871 GB empaquetados; BFP4 unos 4,886 GB; BF16 unos 16,34 GB. El repo completo ocupa 49,0 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal y ttnn.
- GPU consumer: no es el objetivo de esta distribucion; el codigo de ejemplo usa transformers con dtype bfloat16 y device_map="auto", por lo que puede cargarse en GPU con memoria suficiente (aproximadamente 16 GB para BF16), pero los formatos BFP solo son nativos en Tensix.
- Despliegue: transformers para carga de referencia; ttnn para ejecucion en Tensix; scripts pack_tensix.py y verify_grid.py incluidos en cada carpeta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix | 8.000 M | 128.000 (base) | safetensors BFP4/BFP8/BF16 | Apache 2.0 | NPU Tenstorrent Tensix |
| ibm-granite/granite-3.0-8b-instruct | 8.000 M | 128.000 | safetensors BF16 | Apache 2.0 | GPU/CPU genericos |
| Versiones GGUF Q4_K_M de Granite 3.0 8B | 8.000 M | 128.000 (base) | GGUF | Apache 2.0 | CPU y GPU consumer |
| Llama 3.1 8B Instruct | 8.030 M | 128.000 | safetensors, GGUF | Llama 3.1 Community License | GPU/CPU genericos |

La comparativa se limita a aspectos estructurales; no hay datos de benchmarks de tareas en la informacion disponible para comparar rendimiento real entre estas opciones.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del Granite 3.0 8B Instruct original, no documentados en esta model card.
- Riesgo de alucinacion: presente en el modelo base; la cuantizacion BFP4 puede amplificarlo al degradar la fidelidad (KL medio 0,06716 frente a BF16).
- Cobertura de validacion limitada: las metricas KL solo cubren ingles y coreano; el resto de idiomas del modelo base no estan validados en esta distribucion.
- Dependencia de hardware: los formatos BFP4 y BFP8 requieren runtime ttnn y NPU Tensix; fuera de ese hardware hay que usar la carpeta bf16 o el modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar NOTICE y la licencia del modelo base para obligaciones de atribucion.
- Longitud de contexto: aunque el modelo base soporta 128.000 tokens, la model card no confirma que el runtime Tensix soporte esa ventana completa.
- Repositorio reciente y poco adoptado: 180 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion a gran escala.
- Fecha de creacion futura (2026-11-11) en los metadatos: conviene verificar la procedencia y el estado del repositorio antes de depender de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso de cambios: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix/blob/main/NOTICE
