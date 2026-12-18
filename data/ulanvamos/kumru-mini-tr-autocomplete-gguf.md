# ulanvamos/kumru-mini-tr-autocomplete-gguf

## Resumen

Kumru-Mini (y su variante Kumru-2B WSP) es una familia de modelos GGUF derivados de `vngrs/Kumru-2B-Base`, publicados por el usuario `ulanvamos` bajo el identificador `ulanvamos/kumru-mini-tr-autocomplete-gguf`. Estan especializados en autocompletado de texto y prediccion de siguiente palabra en turco, y se distribuyen en cuantizaciones de 4 bits calibradas con `imatrix` para uso local con `llama.cpp` en entornos de baja VRAM.

El modelo resuelve el problema de ejecutar autocompletado turco de calidad en GPU de 4 GB, portatiles ligeros y entornos CPU/RAM, donde un modelo de 2B en precision completa resulta inviable. La ficha incluye tres artefactos: Kumru-2B WSP (18 capas, 2,38B parametros, Q4_K_M e IQ4_XS) y Kumru-Mini-15L WSP (15 capas, 2,03B parametros, podado y destilado, IQ4_XS), todos con contexto de 512 tokens segun el ejemplo de despliegue del autor.

La relevancia actual radica en que el autor reporta que las versiones optimizadas mediante Weight-Space Programming (WSP) superan al modelo base original en continuacion de chat turco, correos formales y texto tecnico TR+EN, manteniendo un peso en disco de entre 1,05 GB y 1,36 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `vngrs/Kumru-2B-Base`); variante WSP y variante Mini-15L podada y destilada |
| Parametros totales | 2.375.138.304 (Kumru-2B WSP, 18 capas); 2,03B (Kumru-Mini-15L WSP, 15 capas) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (valor usado en el ejemplo de `llama-server` del autor); no se especifica contexto maximo nativo |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS (calibradas con `imatrix` turco); el autor remite a otro repo para Q8_0 / Q5_K_M |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `vngrs/Kumru-2B-Base`, un transformer decoder-only de 18 capas y 2,38B parametros. Sobre esa base, el autor aplica Weight-Space Programming (WSP), una tecnica de manipulacion directa de pesos orientada a especializar el modelo en prediccion de siguiente palabra y continuacion de texto en turco sin un ciclo completo de fine-tuning clasico. Las cuantizaciones GGUF emplean calibracion `imatrix` con datos en turco, lo que busca preservar la calidad de las capas mas sensibles en regimen de 4 bits.

La variante Kumru-Mini-15L WSP anade poda estructural (de 18 a 15 capas, reduciendo de 2,38B a 2,03B parametros) y destilacion a partir del modelo de 18 capas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y prediccion de siguiente palabra en turco, con enfasis en autocompletado de chat, correo formal y texto tecnico TR+EN.
- Continuacion de texto en ingles como idioma secundario.
- Uso como modelo de autocompletado interactivo dentro de la aplicacion de escritorio TR Flow (`tr-autocomplete`).
- Integracion con `llama.cpp` mediante `llama-server` y compatible con endpoints de la API de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades multilingues mas alla de turco e ingles.

## Casos de uso

- Autocompletado de correo electronico formal en turco: el modelo puede sugerir continuaciones de frases en registros formales dentro de clientes de correo o editores, aprovechando que el autor evalua explicitamente continuaciones de correo formal turco en el conjunto de 100 prompts no vistos.
- Asistente de escritura en portatiles ligeros: con 1,05 GB en disco (IQ4_XS de Kumru-Mini-15L) y unos 1.189 MiB de VRAM en una RTX 4050, es viable ejecutarlo en equipos con GPU de 4 GB o incluso en CPU/RAM, escenario que el autor declara como objetivo de diseno.
- Autocompletado en editores de codigo con comentarios o documentacion en turco: el modelo cubre continuaciones tecnicas TR+EN, por lo que puede sugerir texto en comentarios y cadenas en proyectos con documentacion mixta.
- Integracion en la aplicacion TR Flow: el modelo se descarga y activa en un clic desde la pestana "Modeller" o mediante "Sistemimi Tara", lo que permite desplegarlo como motor de autocompletado de escritorio sin configuracion manual.
- Servicio local de prediccion de siguiente palabra via API: con `llama-server -m ... -ngl 99 -c 512 --port 8080`, puede exponerse un endpoint HTTP local para que otras aplicaciones del usuario consuman sugerencias de continuacion.
- Ahorro de bateria en entornos de escritorio: al ejecutar un modelo de 2B en 4 bits con contexto corto (512 tokens), el consumo energetico es bajo en comparacion con modelos de mayor tamano, lo que encaja con el objetivo declarado de eficiencia energetica.
- Prototipado de funciones de autocompletado en turco: investigadores y desarrolladores pueden evaluar rapidamente la calidad de continuacion en turco con los tres artefactos publicados (Q4_K_M, IQ4_XS y Mini-15L) sin necesidad de infraestructura GPU dedicada.

## Benchmarks y rendimiento

El autor publica resultados sobre 100 prompts en turco no vistos:

| Modelo | Capas / Parametros | Top-1 | Top-3 | Top-5 | MRR | Guard PPL |
|---|---|---|---|---|---|---|
| Kumru-2B-Base (baseline) | 18L / 2,38B | 44,0% | 62,0% | 67,0% | 0,524 | 24,00 |
| Kumru-2B WSP | 18L / 2,38B | 50,0% | 69,0% | 75,0% | 0,597 | 25,29 |
| Kumru-Mini-15L WSP (podado + destilado) | 15L / 2,03B | 47,0% | 64,0% | 73,0% | 0,570 | 26,32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el autor, medido en RTX 4050): 1.501 MiB para Q4_K_M (1,36 GB en disco), aproximadamente 1.350 MiB para IQ4_XS de 18 capas (1,22 GB en disco) y 1.189 MiB para Kumru-Mini-15L IQ4_XS (1,05 GB en disco).
- GPU recomendadas: el autor disena el modelo para GPU de 4 GB; el dato de VRAM se reporta sobre una RTX 4050. No se proporcionan mediciones en A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, RTX 4050 y superiores de la misma generacion o gama). Tambien se declara compatible con entornos CPU/RAM.
- Opciones de despliegue: `llama.cpp` / `llama-server` (comando de ejemplo del autor con `-ngl 99 -c 512`), aplicacion de escritorio TR Flow (`TRFlow.exe`) y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Top-1 turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumru-2B WSP (Q4_K_M) | 2,38B (18L) | 512 tokens (ejemplo del autor) | 50,0% | Apache-2.0 | GGUF en Hugging Face |
| Kumru-Mini-15L WSP (IQ4_XS) | 2,03B (15L) | 512 tokens (ejemplo del autor) | 47,0% | Apache-2.0 | GGUF en Hugging Face |
| Kumru-2B-Base | 2,38B (18L) | no disponible | 44,0% | Apache-2.0 | Hugging Face (`vngrs/Kumru-2B-Base`) |
| Ulanvamos Bilge 5B TR Autocomplete | 5B (aprox.) | no disponible | no disponible | no disponible | GGUF en Hugging Face (`ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf`) |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en autocompletado y prediccion de siguiente palabra en turco; su uso como asistente general de chat o razonamiento no esta validado en la informacion disponible.
- El contexto de 512 tokens indicado en el ejemplo de despliegue limita el uso a continuaciones cortas; no se documenta el contexto maximo nativo del modelo base.
- La cobertura linguistica se limita a turco e ingles; no se documenta soporte para otras lenguas.
- El autor reporta un aumento de la perplejidad de guarda (Guard PPL) en las variantes WSP respecto al baseline (25,29 y 26,32 frente a 24,00), lo que sugiere una ligera perdida de generalidad en el modelo especializado.
- La variante Kumru-Mini-15L WSP aplica poda y destilacion, lo que puede degradar capacidades no evaluadas en el benchmark de 100 prompts turcos.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `vngrs/Kumru-2B-Base` debe verificarse por separado para confirmar compatibilidad de licencias en produccion.
- El modelo tiene 542 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ulanvamos/kumru-mini-tr-autocomplete-gguf
- Modelo base: https://huggingface.co/vngrs/Kumru-2B-Base
- Repositorio con cuantizaciones de mayor precision y LoRA: https://huggingface.co/ulanvamos/kumru-2b-tr-autocomplete-gguf
- Aplicacion de escritorio TR Flow: https://github.com/ulanvamos/tr-autocomplete
- Modelo de autocompletado 5B: https://huggingface.co/ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf
- Modelo de embeddings para Auto-RAG: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
