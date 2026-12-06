# Shockem/Qwen3.8-27b-Terse-Coder-Basalt

## Resumen

Qwen3.8-27b-Terse-Coder-Basalt es un empaquetado en formato Basalt del checkpoint NVFP4 de Shockem/Qwen3.8-27b-Terse-Coder, un ajuste fino de Qwen/Qwen3.8-27B orientado a generacion de codigo con cadenas de razonamiento reducidas. El autor del empaquetado y del ajuste es Shockem, mientras que el modelo base original procede del equipo Qwen de Alibaba Cloud. El objetivo declarado es conservar la correccion del modelo base en tareas de codigo y razonamiento reduciendo aproximadamente a una decima parte el numero de tokens de chain-of-thought, lo que se traduce en menor latencia y coste por respuesta.

El artefacto publicado no son pesos en safetensors ni GGUF, sino un pack Basalt version 2 con arquitectura declarada `qwen35`, cuantizado de forma mixta: capas MLP y cabeza de salida en NVFP4, proyecciones de atencion y GDN en FP8 E4M3, y embeddings en BF16. Incluye ademas un proyector de vision y un drafter de decodificacion especulativa (z-lab/Qwen3.8-27B-DFlash2) almacenado en Q8_0 con normas en F32.

La relevancia practica del pack es que permite servir un modelo de 27B con contexto de 131072 tokens en dos GPU de consumo (2x RTX 5060 Ti de 16 GB) mediante reparto por capas, con KV cache en int8 y decodificacion especulativa. El autor reporta velocidades de decodificacion de 62,5 tok/s en prosa y 75,4 tok/s en codigo, y prefill de hasta 5164 tok/s a 32k de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas GDN (identificador de arquitectura en el pack: `qwen35`) |
| Parametros totales | 27B (derivado del nombre; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131072 tokens (segun la medicion reportada) |
| Tipos de cuantizacion | NVFP4 (MLP y cabeza de salida), FP8 E4M3 (proyecciones de atencion y GDN), BF16 (embeddings); drafter en Q8_0 con normas F32; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack version 2 (`.basalt`), 23,7 GB; no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.8-27B, un transformer de 27B parametros con atencion y capas GDN (probablemente un mecanismo de atencion lineal o hibrido, aunque la model card no lo detalla). Sobre el se aplico un adaptador denominado Terse-Coder, fusionado en el merge `r8sel-ep1` (ronda 8, seleccion final). El ajuste esta orientado a reducir la verbosidad del razonamiento: el autor afirma que se recorta el chain-of-thought a cerca de una decima parte en tareas de codigo manteniendo la correccion, aunque no se documentan el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El pack Basalt introduce dos innovaciones de despliegue. La primera es la cuantizacion mixta por tipo de capa (NVFP4 para las matrices grandes, FP8 para proyecciones sensibles, BF16 para embeddings), que reduce el peso a 23,7 GB. La segunda es la decodificacion especulativa mediante un block drafter DFlash2 almacenado en el propio pack, con tasas de aceptacion medidas de 0,39 en prosa y 0,47 en codigo. El pack tambien fija los parametros de muestreo recomendados: temperature 0,6, top_p 0,95, top_k 20.

## Capacidades

- Generacion de codigo con cadenas de razonamiento abreviadas (Terse-Coder), manteniendo correccion segun el autor.
- Razonamiento general y matematico (se reportan resultados en GSM8K y GPQA del checkpoint original).
- Modo de razonamiento explicito con etiquetas think (el modelo base Qwen3 lo soporta; el ajuste reduce su longitud).
- Capacidades de vision a traves del proyector incluido en el pack.
- Soporte de tool calling y function calling, validado en el harness del autor (prueba de "tools" superada).
- Salida estructurada en JSON, validada en el harness del autor.
- Uso en agentes y razonamiento multi-paso, con compactacion de contexto validada en el harness.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa integrada para acelerar la inferencia.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar y corregir codigo, con la ventaja de que el ajuste Terse-Coder reduce los tokens de razonamiento y por tanto la latencia y el coste por peticion.
- Agentes de codigo multi-paso: gracias al soporte de tool calling y a la compactacion de contexto validada, puede encadenar llamadas a herramientas (ejecutar tests, leer ficheros, aplicar parches) dentro de una ventana de 131072 tokens.
- Asistentes de atencion al cliente tecnicos: la ventana de contexto larga permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, con salidas en JSON para integracion en backends.
- Extraccion y transformacion de datos estructurados: la validacion de salida JSON en el harness del autor lo hace adecuado para convertir texto libre en esquemas definidos dentro de pipelines ETL.
- Razonamiento sobre documentacion tecnica: con 131072 tokens de contexto puede procesar manuales, especificaciones o bases de codigo completas y responder preguntas con referencias al contenido.
- Despliegue en hardware de consumo: al caber en 2x RTX 5060 Ti de 16 GB con reparto por capas, es viable para prototipado, entornos de desarrollo locales o servicios de baja concurrencia sin GPU de datacenter.
- Tareas con vision: el proyector incluido permite procesar capturas de pantalla, diagramas o imagenes de documentacion junto con texto, por ejemplo para interpretar errores en interfaces o extraer informacion de diagramas de arquitectura.

## Benchmarks y rendimiento

Resultados reportados por el autor para el checkpoint original sobre vLLM (no re-ejecutados en este pack):

| Benchmark | Resultado |
|---|---:|
| HE+ | 91,5 |
| MBPP+ | 79,4 |
| GSM8K | 98,5 |
| GPQA | 79,8 |

Rendimiento medido del pack Basalt en 2x RTX 5060 Ti 16 GB (reparto por capas 0-31 y 32-63, contexto 131072, KV int8, `--spec 16`):

| Metrica | Valor |
|---|---:|
| Prefill 512 tokens (tok/s) | 3360 |
| Prefill 4k tokens (tok/s) | 3730 |
| Prefill 32k tokens (tok/s) | 5164 |
| Prefill 64k tokens (tok/s) | 4457 |
| Decode prosa, 512 tokens, temp 0,7 (tok/s) | 62,5 (aceptacion del drafter 0,39) |
| Decode codigo, 512 tokens, temp 0,7 (tok/s) | 75,4 (aceptacion del drafter 0,47) |
| Harness interno (15 pruebas) | 15/15 en 26 s |

## Requisitos de hardware

- VRAM estimada: 23,7 GB de pesos del pack, mas KV cache int8 para 131072 tokens y buffers de activaciones; el autor lo ejecuta en 2x RTX 5060 Ti de 16 GB (32 GB totales) con reparto por capas.
- GPU recomendadas: 2x RTX 5060 Ti 16 GB (configuracion medida); para una sola GPU se necesitaria al menos 24-32 GB de VRAM, aunque no se documenta esa configuracion.
- Cabe en GPU de consumo: si, en la configuracion de dos GPU de 16 GB reportada; no se confirma en una unica GPU de consumo.
- Opciones de despliegue: el runtime Basalt (`basalt serve`) es el unico documentado; los benchmarks del checkpoint original se hicieron en vLLM, pero no se indica que el pack `.basalt` sea compatible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 62,5 tok/s en prosa y 75,4 tok/s en codigo en decodificacion; prefill entre 3360 y 5164 tok/s segun longitud de contexto, en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Qwen3.8-27b-Terse-Coder-Basalt | 27B | 131072 | Apache 2.0 | Basalt pack (NVFP4/FP8/BF16) | Ajuste Terse-Coder, decodificacion especulativa integrada |
| Shockem/Qwen3.8-27b-Terse-Coder | 27B | no disponible | Apache 2.0 | no disponible | Checkpoint original del ajuste, sin empaquetar |
| Shockem/Qwen3.8-27b-Terse-Coder-NVFP4 | 27B | no disponible | Apache 2.0 | NVFP4 | Checkpoint NVFP4 del que se construyo el pack |
| Qwen/Qwen3.8-27B | 27B | no disponible | Apache 2.0 | no disponible | Modelo base sin ajuste Terse-Coder |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks de HE+, MBPP+, GSM8K y GPQA corresponden al checkpoint original en vLLM y no se han re-ejecutado sobre este pack, segun admite el propio autor.
- El formato Basalt es propietario del runtime `basalt`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La cuantizacion mixta NVFP4/FP8 puede introducir degradacion respecto al checkpoint en BF16; no se publican comparaciones de calidad entre ambos.
- El ajuste Terse-Coder reduce el razonamiento explicito, lo que puede afectar a tareas que se benefician de cadenas de pensamiento largas.
- No se documentan los idiomas soportados ni la composicion del dataset de entrenamiento, por lo que el comportamiento multilingue es incierto.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la model card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen y del drafter DFlash2, cuyas licencias no se detallan en la informacion proporcionada.
- El numero de descargas (103) y likes (1) es bajo, lo que indica poca validacion por parte de la comunidad.
- El contexto de 131072 tokens requiere KV cache int8 y memoria adicional; en configuraciones de menor VRAM habria que reducirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-Basalt
- Checkpoint original del ajuste: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder
- Checkpoint NVFP4 de origen: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter de decodificacion especulativa: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Plantilla de chat para agentes: https://huggingface.co/Shockem/froggeric-terse-coder
