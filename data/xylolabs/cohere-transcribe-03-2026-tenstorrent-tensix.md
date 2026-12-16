# Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix

## Resumen

Cohere Transcribe for Tenstorrent Tensix es un paquete de pesos de reconocimiento automático del habla (ASR) derivado de CohereLabs/cohere-transcribe-03-2026, preparado por Xylolabs para su ejecución en NPUs Tensix de Tenstorrent. No es un modelo entrenado desde cero: se trata de una conversión de los operandos del modelo base a formatos adecuados para el hardware Tensix, con cuantización BFP8 (block floating point de 8 bits) para una parte de los pesos y BF16/FP32 para el resto.

El repositorio contiene únicamente los componentes de operadores del reconocedor (frontend, 48 capas de encoder, 8 capas de decoder y la cabeza de salida), distribuidos en un único directorio `components-bfp8/` de 4,23 GB. El modelo base soporta reconocimiento de voz en coreano e inglés, y esta versión mantiene esa cobertura idiomática.

Su relevancia radica en que facilita el despliegue de un modelo ASR de Cohere Labs en aceleradores de Tenstorrent (Wormhole, Blackhole), una alternativa a GPU para inferencia de voz en entornos de borde o centros de datos con NPUs. La licencia Apache 2.0 y la disponibilidad de los pesos en safetensors permiten su integración en pipelines propios, aunque requiere un adaptador de integración específico que respete el layout de cada operando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (48 capas de encoder, 8 capas de decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (494 operandos, valores BFP8 almacenados en BF16), BF16 (1.258 operandos), FP32 (135 operandos estáticos) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (componentes por capa en `components-bfp8/`) |

## Arquitectura y entrenamiento

El modelo base CohereLabs/cohere-transcribe-03-2026 es un reconocedor automático del habla con arquitectura transformer encoder-decoder: 48 capas de encoder y 8 capas de decoder, más un frontend de procesado de audio y una cabeza de salida. Esta release de Xylolabs no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica de esta release es la preparación de los pesos para NPUs Tensix: los operandos se reorganizan en tres categorías según su precisión y función (BFP8 para el grueso de los cómputos, BF16 para operandos que requieren mayor rango dinámico y FP32 para operandos estáticos). El README advierte que cualquier adaptador de integración debe preservar el layout y la preparación de cada operando, incluyendo el escalado de query plegado (folded query scaling) y la normalización por lotes (batch normalization). El repositorio incluye un script `load_components.py` que permite iterar por componente (por ejemplo, `encoder_00`) y obtener nombre, forma y dtype de cada tensor.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano e inglés.
- Procesado de audio mediante un frontend incluido en los componentes.
- Pipeline de inferencia de tipo encoder-decoder, adecuado para transcripción de audio a texto.
- Preparado para ejecución en NPUs Tensix de Tenstorrent (Wormhole, Blackhole) mediante adaptador de integración.
- Carga de componentes individuales por capa mediante PyTorch y safetensors, lo que permite streaming de memoria.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido; no disponibles en la información proporcionada.

## Casos de uso

- Transcripción de reuniones en coreano e inglés: el modelo puede convertir audio de reuniones bilingües en texto, aprovechando su cobertura de ambos idiomas y su arquitectura encoder-decoder para audio de duración variable.
- Subtitulado automático de vídeo en entornos de borde: al ejecutarse sobre NPUs Tensix de bajo consumo, es adecuado para generar subtítulos en dispositivos o servidores con aceleradores Tenstorrent sin depender de GPU.
- Atención al cliente con transcripción de llamadas: permite convertir grabaciones de llamadas en coreano o inglés a texto para su posterior análisis, clasificación o almacenamiento en sistemas CRM.
- Pipelines de accesibilidad: transcripción en tiempo casi real de contenido hablado para generar transcripciones y subtítulos accesibles en aplicaciones de formación o medios.
- Procesado por lotes de archivos de audio: el streaming por componente (`iter_component`) facilita cargar capas individuales y procesar grandes volúmenes de audio sin mantener todo el modelo en memoria a la vez.
- Integración en sistemas de búsqueda sobre audio: transcripción previa de archivos de audio para indexar su contenido textual y habilitar búsqueda semántica o por palabras clave.
- Evaluación de hardware Tenstorrent: sirve como banco de pruebas para validar el rendimiento de NPUs Tensix con un modelo ASR real de tamaño medio (4,23 GB de pesos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 4,23 GB en disco; la memoria necesaria en ejecución depende del adaptador de integración y del streaming por componente, pero no está cuantificada en la información disponible.
- GPU recomendadas: no aplica directamente, ya que los pesos están preparados para NPUs Tensix de Tenstorrent (Wormhole, Blackhole). No se documentan requisitos para GPU.
- Cabe en consumer GPU: no disponible; el formato BFP8 está orientado a Tensix, no a GPU convencionales.
- Opciones de despliegue: carga mediante PyTorch y safetensors con el script `load_components.py` incluido; requiere un adaptador de integración para Tensix que preserve el layout de operandos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix | no disponible | no disponible | ko, en | Apache 2.0 | Hugging Face (componentes BFP8/BF16/FP32) |
| CohereLabs/cohere-transcribe-03-2026 (modelo base) | no disponible | no disponible | ko, en | Apache 2.0 | Hugging Face |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos ASR alternativos, por lo que la comparativa se limita al modelo base y a esta release preparada para Tensix.

## Limitaciones y advertencias

- Solo soporta coreano e inglés; no se documentan otros idiomas.
- No es un modelo autónomo completo: contiene únicamente los componentes de operadores, por lo que requiere un adaptador de integración para Tensix que preserve el layout y la preparación de cada operando (incluido el escalado de query plegado y la normalización por lotes).
- Los pesos están orientados a NPUs Tensix de Tenstorrent; no se garantiza su funcionamiento en GPU o CPU convencionales sin conversión adicional.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación en transcripciones: no se documentan métricas de error (WER) en la información disponible, por lo que la precisión real en producción no está verificada.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE con la identificación del snapshot de origen y la preparación.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto; no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Repositorio del loader y assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados de búsqueda web: sin relación con el modelo (resultados sobre productos de limpieza para bebés; no relevantes).
