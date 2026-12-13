# ooguz/ozgur-v1-24m

## Resumen

Özgür Yapay Zeka v1 (24,1M) es un modelo de lenguaje generativo de tipo GPT entrenado desde cero por el desarrollador independiente ooguz, dentro del proyecto Özgür Yapay Zeka, cuyo objetivo es publicar de forma abierta no solo los pesos, sino tambien el codigo de entrenamiento, el pipeline de datos y las pruebas de reproducibilidad. Con 24.135.168 parametros, 10 capas, dimension de modelo 384 y 6 cabezas de atencion, se trata de un modelo pequeno orientado a la investigacion y a la docencia mas que a produccion.

El modelo usa un tokenizador BPE de nivel de byte con vocabulario de 16.384 tokens (`bpe16k_v1`) y fue entrenado durante 100.000 pasos sobre un corpus construido a partir de 14 volcados de cirrussearch de proyectos Wikimedia, con ponderacion x4 para el turco. Su ventana de contexto es de solo 256 tokens, lo que limita severamente los casos de uso practicos. Los pesos estan en float32 (96,5 MB) y se distribuyen en formato safetensors, aunque la arquitectura no sigue el formato estandar de `transformers`, sino una clase `GPT` propia definida en el repositorio de GitHub.

La relevancia del modelo es fundamentalmente metodologica: el autor publica hashes SHA-256 de pesos, datos y manifiestos, demuestra que una reejecucion ininterrumpida de 3,4 dias reproduce exactamente el mismo checkpoint, y verifica la reconstruccion del pipeline de datos en una Apple M1 byte a byte. Es, por tanto, un ejemplo de entrenamiento reproducible y auditable en CPU, no un modelo competitivo en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only (clase `GPT` propia, no compatible con `transformers`) |
| Parametros totales | 24.135.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); codigo GPL-3.0-or-later; datos con sus licencias originales |
| Formato de pesos | safetensors (`model.safetensors`, float32, 96,5 MB); checkpoint original `ozgur-v1.pt` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT con 10 capas, `d_model` de 384, 6 cabezas de atencion y vocabulario de 16.384 tokens. El tokenizador es un BPE de nivel de byte (`merges.txt`, `bpe.json`) entrenado sobre el corpus propio. El entrenamiento se realizo durante 100.000 pasos sobre 14 volcados de cirrussearch de proyectos Wikimedia fechados el 2025-12-29, con el turco sobremuestreado x4. El dataset se publica como `ooguz/ozgur-yz-veri` e incluye SHA-256 por fichero y procedencia por documento (`*.koken.tsv`).

No se menciona uso de RLHF, DPO ni fine-tuning por instrucciones: el modelo es un modelo base de lenguaje. La innovacion tecnica destacable no esta en la arquitectura sino en la ingenieria de reproducibilidad: el autor documenta la perdida de validacion final (3,40433), una evaluacion sobre un conjunto fijo de 8.192 ventanas de 256 tokens (3,38377 en CPU fp32), la reejecucion completa bit a bit del entrenamiento y la reconstruccion del pipeline de datos en Apple M1 con hashes identicos. La plataforma de referencia es un HP Z240 con Python 3.12.3 y PyTorch 2.14.1+cpu, lo que confirma que el modelo se entreno en CPU.

## Capacidades

- Generacion de texto autoregresiva basica en turco e ingles.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- Decodificacion codiciosa determinista mediante `kullan.py`; muestreo disponible en `uret.py` del repositorio.
- Servidor con API compatible con OpenAI en `araclar/sunucu.py` del repositorio.
- Capacidad multilingue limitada a turco e ingles, con el turco como idioma principal.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se han documentado capacidades de codigo o matematicas mas alla de las que emergen de forma marginal en un modelo de este tamano.

## Casos de uso

- Docencia e investigacion sobre entrenamiento de LLM: el modelo permite reproducir de principio a fin un entrenamiento completo en CPU con hashes verificables, ideal para cursos y talleres.
- Estudio de tokenizadores BPE: el vocabulario de 16.384 tokens y los ficheros `merges.txt`/`bpe.json` permiten analizar el efecto del tamano de vocabulario en un corpus turco.
- Auditoria de pipelines de datos: los manifiestos y hashes por fichero y por documento permiten practicar trazabilidad y verificacion de datasets.
- Pruebas de infraestructura de inferencia: con 24M parametros y 96 MB en float32, sirve para validar despliegues ligeros (servidor compatible con OpenAI del propio repositorio) antes de escalar a modelos mayores.
- Generacion de texto de relleno o continuaciones cortas en turco para prototipos de interfaz, asumiendo la baja calidad esperable en un modelo de este tamano.
- Experimentos de decodificacion determinista: la decodificacion codiciosa reproducible en la misma plataforma facilita comparaciones controladas entre checkpoints.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni tareas que requieran contexto largo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida de validacion final | 3,40433 |
| Perdida en conjunto fijo (8.192 ventanas de 256 tokens, CPU fp32) | 3,38377 |
| Perdida en Apple M1, semilla 1234 | 3,40665 (+0,07 %) |
| Media de 3 semillas en M1 | 3,38719 (σ 0,04088; ±2σ [3,30542, 3,46896]) |
| Belebele | 0,26 (nivel de azar) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (96,5 MB de pesos mas activaciones y cache KV para 256 tokens).
- Cabe holgadamente en cualquier GPU de consumo, e incluso en CPU; el entrenamiento de referencia se hizo en un HP Z240 sin GPU.
- GPU recomendadas: no se requieren; cualquier GPU con al menos 1-2 GB de memoria es suficiente. Tambien funciona en Apple M1 (verificado por el autor).
- Opciones de despliegue: script `kullan.py` (generacion codiciosa), `uret.py` (muestreo) y `araclar/sunucu.py` (servidor compatible con OpenAI) del repositorio de GitHub. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura no es compatible con `transformers`.
- Latencia y throughput: no disponible; al ser un modelo de 24M parametros en CPU, la generacion es rapida en terminos absolutos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Özgür Yapay Zeka v1 24M | 24,1M | 256 | CC BY-SA 4.0 (pesos), GPL-3.0-or-later (codigo) | Hugging Face + GitHub, sin integracion en `transformers` |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face, ampliamente integrado |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face, integrado en `transformers` |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face, integrado en `transformers` |

La comparacion es desfavorable en capacidades: los modelos alternativos tienen entre 5 y 45 veces mas parametros, contexto de 4 a 8 veces mayor, licencias mas permisivas y soporte nativo en el ecosistema `transformers`. La ventaja diferencial de Özgür v1 es la reproducibilidad documentada y la publicacion completa del pipeline, no el rendimiento.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens, insuficiente para practicamente cualquier tarea conversacional o de documento.
- Rendimiento en Belebele al nivel del azar (0,26), lo que indica ausencia de comprension lectora multilingue util.
- Modelo base sin ajuste por instrucciones: no sigue ordenes, no mantiene formato y puede producir texto incoherente.
- Riesgo elevado de alucinacion y de continuaciones gramaticales sin fundamento factual.
- Entrenado sobre volcados de Wikimedia, por lo que hereda sesgos y desequilibrios del corpus; el turco esta sobremuestreado x4.
- Licencia CC BY-SA 4.0 en los pesos: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede ser incompatible con uso comercial propietario. El codigo es GPL-3.0-or-later y los datos conservan sus licencias originales.
- No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere el codigo del repositorio de GitHub.
- La reproducibilidad bit a bit esta verificada en la plataforma de referencia (HP Z240, CPU, PyTorch 2.14.1+cpu); en otras plataformas la perdida varia ligeramente (por ejemplo, +0,07 % en Apple M1 con semilla 1234).
- Sin descargas ni likes en el momento de la consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-v1-24m
- Repositorio del proyecto: https://github.com/ooguz/ozgur-yz
- Version del checkpoint original: https://github.com/ooguz/ozgur-yz/releases/tag/model-v1
- Script de muestreo: https://github.com/ooguz/ozgur-yz/blob/main/uret.py
- Servidor compatible con OpenAI: https://github.com/ooguz/ozgur-yz/blob/main/araclar/sunucu.py
- Dataset: https://huggingface.co/datasets/ooguz/ozgur-yz-veri
