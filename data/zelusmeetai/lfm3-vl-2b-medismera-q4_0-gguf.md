# zelusmeetai/LFM3-VL-2B-medismera-Q4_0-GGUF

## Resumen

LFM3-VL-2B-medismera-Q4_0-GGUF es una cuantizacion pura en Q4_0, en formato GGUF, del modelo multimodal medismera/LFM3-VL-2B-Surgical-Abliterated, a su vez derivado de la familia LFM3-VL-2B de Liquid AI. El modelo base combina vision y lenguaje con aproximadamente 1.730 millones de parametros (1.728.801.600 segun los metadatos del Hub) y esta orientado a tareas quirurgicas y medicas. Esta version la publica el usuario zelusmeetai con un unico archivo de 982.037.600 bytes (unos 0,98 GB), pensado para ejecucion on-device.

La relevancia de esta ficha radica en que el backend Qualcomm Hexagon (NPU) de llama.cpp y determinadas rutas de autotest en GPU exigen pesos en bloques Q4_0, y los GGUF publicados del modelo base mezclan otros tipos de cuantizacion. Esta variante mantiene todos los pesos cuantizables en Q4_0 mediante la opcion `--pure` de `llama-quantize`, lo que la hace adecuada para despliegues en dispositivos con NPU o en entornos con requisitos estrictos de tipo de bloque.

El modelo se distribuye bajo la LFM Open License v1.0, que permite uso comercial por debajo de 10 millones de USD de ingresos anuales. No se dispone de informacion sobre idiomas soportados, pipeline ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal vision-lenguaje de la familia LFM3-VL-2B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuantizacion pura, todos los pesos cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (un unico archivo: `LFM3-VL-2B-Surgical-Abliterated-Q4_0.gguf`, 982.037.600 bytes) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada. Por la nomenclatura (LFM3-VL-2B) y los tags del repositorio, se trata de un modelo multimodal de vision y lenguaje de aproximadamente 2.000 millones de parametros, derivado de la familia LFM3 de Liquid AI y ajustado posteriormente en el modelo intermedio `medismera/LFM3-VL-2B-Surgical-Abliterated`, cuyo nombre sugiere un proceso de ablacion o ajuste orientado a dominio quirurgico. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion: se parte del GGUF Q8_0 de mradermacher (commit `98588af5cc8487c191e896b1970c099221a15eb9`, SHA-256 `0e79bfd4fe30186741050ccff8e702cb7de2bec33a1cef72342813303fbaea67`) y se re-cuantiza con `llama-quantize --allow-requantize --pure` de llama.cpp release b13368, forzando Q4_0 en todos los bloques cuantizables. El archivo resultante tiene SHA-256 `946c5155717bc1fc3e18671b2d764b603ee57934e9dfe3e654e9c3cc728b630c`.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Procesamiento multimodal de vision y lenguaje, heredado del modelo base LFM3-VL-2B (no se detallan las tareas concretas de vision en la informacion disponible).
- Orientacion a dominio medico y quirurgico por el ajuste del modelo base (`Surgical-Abliterated`).
- Ejecucion on-device mediante llama.cpp, compatible con el backend Qualcomm Hexagon (NPU) y rutas de autotest en GPU que requieren bloques Q4_0.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, function calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en dispositivos con NPU Qualcomm Hexagon: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este GGUF permite ejecutar el modelo en moviles, tablets o equipos embebidos con Snapdragon sin mezclar tipos de bloque.
- Asistencia quirurgica en entornos con recursos limitados: el ajuste `Surgical-Abliterated` del modelo base sugiere uso como asistente de consulta o soporte a personal sanitario en escenarios de baja conectividad, con un archivo de menos de 1 GB.
- Prototipado de aplicaciones medicas on-device: permite integrar un modelo vision-lenguaje de 2B en aplicaciones de escritorio o moviles mediante llama.cpp, con huella de memoria reducida gracias a Q4_0.
- Validacion de pipelines de cuantizacion: sirve como referencia reproducible (comando, release y SHA-256 documentados) para equipos que necesitan generar GGUF puros Q4_0 de modelos de la familia LFM3.
- Autotest y benchmarking en GPU: el autor indica que su autotest en GPU requiere bloques Q4_0, por lo que este archivo es adecuado para pruebas de rendimiento comparables entre backends.
- Chat conversacional local: el tag `conversational` y la compatibilidad con endpoints permiten montar un asistente de conversacion local de bajo consumo para tareas generales de texto.
- Educacion e investigacion en IA medica: al ser un modelo pequeno y abierto bajo LFM Open License v1.0, puede usarse en entornos academicos para experimentos de ajuste fino o evaluacion de sesgos en dominio sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 982.037.600 bytes (aproximadamente 0,98 GB); con overhead de contexto y buffers de llama.cpp, cabe holgadamente en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo sin problemas; tambien GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para un modelo de este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM; tambien en CPU y en NPU Qualcomm Hexagon.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con backend Hexagon NPU), Ollama, y servidores compatibles con GGUF como llama-cpp-python o TGI con soporte GGUF; vLLM no soporta GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/LFM3-VL-2B-medismera-Q4_0-GGUF | 1.728.801.600 | no disponible | GGUF Q4_0 puro | LFM Open License v1.0 | Cuantizacion pura Q4_0 para NPU Hexagon |
| medismera/LFM3-VL-2B-Surgical-Abliterated | no disponible | no disponible | safetensors (modelo base) | no disponible | Modelo base ajustado en dominio quirurgico |
| mradermacher/LFM3-VL-2B-Surgical-Abliterated-GGUF | no disponible | no disponible | GGUF (Q8_0 y otras) | no disponible | Fuente del Q8_0 usado para esta cuantizacion; mezcla tipos de bloque |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar ajustado en dominio quirurgico y medico, puede presentar sesgos especificos de ese dominio no documentados.
- Riesgo de alucinacion: inherente a modelos de 2B de parametros; en contextos medicos o quirurgicos, cualquier salida debe validarse por profesionales cualificados.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados en la informacion disponible.
- Restricciones de licencia: LFM Open License v1.0 permite uso comercial solo por debajo de 10 millones de USD de ingresos anuales; por encima es necesario contactar con Liquid AI.
- La cuantizacion Q4_0 pura puede degradar la calidad respecto al Q8_0 o al modelo en precision completa, especialmente en tareas de vision o razonamiento numerico.
- El modelo es una cuantizacion de terceros (zelusmeetai) sobre un ajuste de terceros (medismera) sobre un modelo base de Liquid AI; no hay garantia de validacion clinica ni de evaluacion formal de seguridad.
- El repositorio tiene 227 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se proporciona informacion sobre el pipeline de inferencia ni sobre el procesador de vision necesario para las entradas multimodales en llama.cpp.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/zelusmeetai/LFM3-VL-2B-medismera-Q4_0-GGUF
- Modelo base: https://huggingface.co/medismera/LFM3-VL-2B-Surgical-Abliterated
- GGUF fuente (Q8_0): https://huggingface.co/mradermacher/LFM3-VL-2B-Surgical-Abliterated-GGUF
- Licencia LFM Open License v1.0: disponible en el archivo `LICENSE` del repositorio de Hugging Face.
