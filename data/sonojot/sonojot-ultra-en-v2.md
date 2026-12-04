# SonoJot/sonojot-ultra-en-v2

## Resumen

SonoJot Ultra EN v2 es un modelo de reconocimiento automático del habla (ASR) en inglés, publicado por SonoJot como un fine-tune cuantizado del backbone Qwen/Qwen3-ASR-1.7B-hf. Se distribuye en formato safetensors con pesos empaquetados INT8/UINT4-g32 (1,404 GB) y un vocabulario reducido de 96.242 tokens que restaura los 90.975 tokens ASCII imprimibles, incluyendo 13.492 tokens de puntuación técnica, URL, CLI y correo electrónico. El modelo base tiene 1.307.746.930 parámetros reales según el fichero safetensors.

La propuesta del autor no es solo el modelo, sino un paquete de inferencia completo: incluye recetas de comité U3-Studio (v3.3 por defecto y v3.4g "Studio Max" opcional) y decodificadores Spoken-Structure (ssd_v0.py, ssd_v1.py, ssd_v2.py). Estas recetas combinan el modelo con witnesses adicionales y decodificación estructurada para reducir la tasa de error de palabra (WER) en dictado, reuniones y dominios técnicos como VoiceCodeBench.

Es relevante para desarrolladores que necesitan transcripción en inglés con buen rendimiento en vocabulario técnico y con requisitos de VRAM moderados: el autor reporta 5.167 MiB de VRAM pico en una RTX 5070 de 12 GB y un RTFx efectivo de 16,23x en modo v3.3. La licencia Apache-2.0 y la calibración exclusivamente sobre corpus permisivos (CC-BY-4.0, CC0-1.0) facilitan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (derivado de Qwen3-ASR-1.7B), pesos empaquetados INT8/UINT4-g32 |
| Parametros totales | 1.307.746.930 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit (Gram-GPTQ secuencial capa a capa), pesos empaquetados INT8/UINT4-g32 (`sonojot-g2-packed-v1`); tags indican 4-bit y 8-bit |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1,404 GB), con tokenizer.json, config.json, processor_config.json, generation_config.json, chat_template.jinja |
| Vocabulario | 96.242 tokens retenidos de un vocabulario completo de 151.936 (`en_vocab_keep_ids.json`) |
| Modelo base | Qwen/Qwen3-ASR-1.7B-hf |
| Tamano del repo | 1,4 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-ASR-1.7B, un transformer de reconocimiento del habla. Sobre él se aplica una cuantización GPTQ de 4 bits con calibración Gram-GPTQ secuencial capa a capa, realizada estrictamente sobre 128 clips públicos en inglés (`train_mini`) de LibriSpeech, AMI, Loquacious (CC-BY-4.0) y VoxPopuli (CC0-1.0). El autor indica que esta calibración exclusivamente inglesa elimina la dilución multilingüe y reporta 342/342 tensores con roundtrip bit-exacto y una diferencia absoluta máxima de 0,0 en la capa 0.

La revisión 2 introduce un vocabulario EN+ASCII de 96.242 filas que restaura los 90.975 tokens ASCII imprimibles, incluidos 13.492 tokens de puntuación técnica, URL, CLI y correo electrónico que se habían eliminado en la revisión 1 (80k); según el autor, esto reduce las inserciones en reuniones un 10,91%. Además del modelo, se entregan recetas de inferencia: `u3_studio_v33` (comité de 2 modelos por defecto) y `u3_studio_v34g` ("Studio Max", 4 witnesses, solo metadatos de código sin pesos duplicados), junto con decodificadores Spoken-Structure (ssd_v1.py y recipes/ssd_v2.py) que actúan como post-proceso estructurado. No se detalla en la información disponible el número de tokens de entrenamiento del fine-tune ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en inglés, con salida de transcripción.
- Manejo de vocabulario técnico, URLs, comandos CLI y direcciones de correo gracias al vocabulario ASCII restaurado.
- Decodificación estructurada mediante los decodificadores Spoken-Structure (ssd_v0/v1/v2), que según el autor logran una tasa de falsa edición de 0,000 por cada 1.000 palabras.
- Modos de comité: v3.3 (2 modelos) y v3.4g Studio Max (4 witnesses) para mayor precisión a costa de latencia.
- Optimizado para dictado y transcripción de reuniones en inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo thinking en la información disponible.
- Capacidad multilingüe: no disponible (el modelo es solo inglés).

## Casos de uso

- Dictado profesional: el modelo logra un WER agregado de dictado del 1,407 % en modo v3.3 y 1,288 % en v3.4g, adecuado para herramientas de escritura por voz donde la precisión por palabra es crítica.
- Transcripción de reuniones: con WER agregado de reunión del 3,242 % (v3.3) y 3,097 % (v3.4g), y una reducción del 10,91 % en inserciones gracias al vocabulario ASCII, es apto para actas automáticas y subtitulado de reuniones en inglés.
- Documentación técnica por voz: la restauración de 13.492 tokens de puntuación técnica, URL y CLI permite transcribir comandos, rutas y correos sin deformarlos, útil en entornos de desarrollo.
- VoiceCodeBench y dictado de código: el modelo reporta 86,37 % CTEM en v3.3 y 87,11 % en v3.4g, por lo que puede emplearse en asistentes de voz para escribir código o identificadores técnicos.
- Subtitulado y transcripción de audio público en inglés: con FLEURS en_us WER del 4,619 % (v3.3) y 4,598 % (v3.4g), encaja en pipelines de generación de subtítulos para contenido en inglés.
- Despliegue en estaciones de trabajo con GPU de consumo: con 5.167 MiB de VRAM pico en una RTX 5070 de 12 GB y RTFx de 16,23x, permite transcripción casi en tiempo real en hardware asequible.
- Procesamiento por lotes de audio: el throughput de 16,23x en modo v3.3 permite transcribir grandes volúmenes de audio en servidores con una sola GPU de 12 GB.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Metrica | Standalone EN96K | v3.3 por defecto (2 modelos + SSD v1) | v3.4g Studio Max (4 witnesses + SSD v2) |
|---|---:|---:|---:|
| VoiceCodeBench CTEM (%) | 83,81 | 86,37 | 87,11 |
| VoiceCodeBench Fold-1 CTEM (%) | no disponible | 84,35 | 85,16 |
| VoiceCodeBench TSR (%) | no disponible | 53,33 | 55,67 |
| Dictation WER agregado (%) | 1,684 | 1,407 | 1,288 |
| Meeting WER agregado (%) | 3,506 | 3,242 | 3,097 |
| AMI-SDM-500 WER (%) | 28,430 | 24,204 | 22,600 |
| EDACC-500 WER (%) | 12,660 | 12,226 | 12,125 |
| FLEURS en_us WER (%) | 4,725 | 4,619 | 4,598 |
| SSD False-Edit Rate (por 1k palabras) | no disponible | 0,000 | 0,000 |

Latencia y VRAM medidas por el autor sobre 10 clips públicos (44,925 s de audio, RTX 5070 de 12 GB):

| Modo | Latencia media por clip | RTFx efectivo | VRAM pico de dispositivo | VRAM pico de PyTorch | Delta vs v3.3 |
|---|---:|---:|---:|---:|---:|
| v3.3 por defecto (2 modelos) | 276,8 ms | 16,23x | 5167 MiB | 4,541 GiB | baseline |
| v3.4g gated (10 clips medidos) | 334,4 ms | 13,43x | 5167 MiB | 4,541 GiB | +57,7 ms (+20,83 %), +0 MiB |
| v3.4g esperado (tasas de disparo dev800) | 311,6 ms | 14,42x | 5167 MiB | 4,541 GiB | +34,8 ms (+12,58 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: 5.167 MiB de VRAM pico de dispositivo y 4,541 GiB de VRAM pico de PyTorch en modo v3.3, medidos en una RTX 5070 de 12 GB.
- GPU recomendadas: RTX 5070 de 12 GB (medida por el autor); cualquier GPU con al menos 6 GB de VRAM libre debería ser suficiente según las cifras reportadas. Para mayor throughput, A100 o H100 no están documentadas explícitamente.
- Cabe en GPU de consumo: sí, según la medición en RTX 5070 de 12 GB.
- Opciones de despliegue: el paquete incluye `inference_recipe.json` como contrato de runtime, recetas `recipes/u3_studio_v34g_recipe.json` y `recipes/u3_studio_selector.py`, y decodificadores `ssd_v0.py`, `ssd_v1.py`, `ssd_v2.py`. No se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia media de 276,8 ms por clip y RTFx efectivo de 16,23x en v3.3; 334,4 ms y 13,43x en v3.4g gated; 311,6 ms y 14,42x en v3.4g esperado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SonoJot Ultra EN v2 | 1.307.746.930 | no disponible | en | apache-2.0 | Fine-tune cuantizado GPTQ 4-bit de Qwen3-ASR-1.7B con recetas de comité y SSD |
| Qwen/Qwen3-ASR-1.7B-hf | no disponible (modelo base) | no disponible | no disponible | apache-2.0 | Modelo base sin cuantizar; no se dispone de sus benchmarks en la información proporcionada |
| Whisper large-v3 | no disponible | no disponible | multilingüe | MIT (según conocimiento general, no verificado en esta búsqueda) | No se dispone de comparación numérica en la información proporcionada |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación numérica fiable.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- El WER en AMI-SDM-500 es alto (22,60 % en v3.4g), lo que indica dificultad en audio de reuniones con solapamientos o ruido.
- Los benchmarks y métricas de latencia proceden del propio autor y no han sido verificados de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la ficha.
- Las recetas de comité (v3.3 y v3.4g) añaden latencia (hasta +20,83 % en v3.4g gated) y complejidad de despliegue frente al modo standalone.
- Riesgo de alucinación y de inserciones en audio con ruido o dominio no cubierto por la calibración (LibriSpeech, AMI, Loquacious, VoxPopuli).
- La cuantización GPTQ 4-bit puede degradar la precisión frente al modelo base sin cuantizar en dominios no representados en la calibración.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las licencias de los corpus de calibración (CC-BY-4.0 requiere atribución en algunos casos) y del modelo base.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de los benchmarks citados.
- El formato de pesos empaquetado propietario (`sonojot-g2-packed-v1`) puede requerir el código de inferencia del autor; no se garantiza compatibilidad con runtimes estándar.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-ultra-en-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
