# YourHighnessLA/L0xRE-27b-Low-MTP

## Resumen

L0xRE-27b-Low-MTP es una cuantizacion GGUF de baja precision del modelo base Qwen/Qwen3.8-27B, publicada por el usuario YourHighnessLA bajo el paraguas del proyecto L0xRE. Se trata de la variante "auto-redactora" (self-drafting) de L0xRE-27b-Low: mantiene los mismos pesos cuantizados a aproximadamente 2-3 bits por peso en las proyecciones, con embeddings y capa de salida en mayor precision, y anade un bloque de prediccion nextn/MTP (multi-token prediction) de unos 830 MB que permite decodificacion especulativa sin necesidad de un fichero drafter separado.

El modelo conserva la arquitectura hibrida del Qwen3.8-27B original: 64 bloques transformer mas un bloque MTP adicional, contexto nativo de 262.144 tokens y un vocabulario de 248.320 entradas. El objetivo declarado es el despliegue en un solo fichero con aceleracion de decodificacion integrada, reduciendo el consumo de RAM/VRAM frente a la version sin cuantizar y evitando la gestion de un segundo modelo drafter.

Es relevante ahora porque propone una via para servir modelos de gran contexto en GPUs de consumo (12 GB) mediante atencion dispersa y decodificacion especulativa integrada, aunque con una dependencia critica: requiere el runtime propietario L0xRE (BeeLLama), no el llama.cpp estandar. El checkpoint se presenta como cualificacion historica sobre un runtime pre-release SM89, no como una configuracion soportada del runtime actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (64 bloques) + 1 bloque nextn/MTP, sobre base Qwen3.8-27B |
| Parametros totales | 5.208.892.416 (segun safetensors del repo); la model card describe el modelo como "27B-parameter hybrid" |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF de bajo bit (~2-3 bpw en proyecciones, mayor precision en embeddings y salida) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research-terms-derivative (terminos de investigacion/comunidad del modelo base Qwen3.8-27B); runtime bajo licencia BeeLlama |
| Formato de pesos | GGUF (llama.cpp / runtime L0xRE) |
| Vocabulario | 248.320 tokens |
| Tamano del fichero | 9.468.579.616 bytes (~9,5 GB) |
| SHA-256 | `746bd40841fb18b9c1918923e89c007df70b5e4f3de64290d1399593e70c96b0` |
| Runtime requerido | L0xRE (BeeLLama), no compatible con llama.cpp estandar, Ollama, LM Studio, Transformers ni SGLang |

## Arquitectura y entrenamiento

El modelo es una cuantizacion derivada del Qwen3.8-27B, no un entrenamiento desde cero. La model card indica que comparte los mismos pesos V1 que la build estandar L0xRE-27b-Low, es decir, no hay un ciclo de entrenamiento propio documentado en la informacion disponible. La arquitectura descrita es hibrida: 64 bloques transformer mas un bloque nextn/MTP que habilita la prediccion de multiples tokens por paso, lo que permite la decodificacion especulativa auto-contenida mediante el flag `--spec-type draft-mtp`.

La innovacion tecnica central es la combinacion de cuantizacion agresiva (~2-3 bpw) en las proyecciones con atencion dispersa (sparse attention) en el runtime L0xRE, que segun la model card permite servir 262.144 tokens en tarjetas de 12 GB. El bloque MTP anade 830 MB y actua como drafter interno: cuando se usa un drafter externo (DFlash2), el bloque MTP queda inactivo y la build estandar resulta preferible por ser 830 MB menor con igual velocidad y calidad. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo razonamiento (`--reasoning on --reasoning-effort medium` en el ejemplo de arranque).
- Decodificacion especulativa auto-contenida mediante bloque MTP integrado (ruta `draft-mtp`), sin drafter externo.
- Compatibilidad con drafter externo DFlash2-Q4 como alternativa (bloque MTP inactivo en ese caso).
- Contexto largo nativo de 262.144 tokens, sujeto a la configuracion de atencion dispersa del runtime.
- Generacion de codigo: las mediciones de velocidad se realizan sobre decodificacion de codigo (143 tok/s en RTX 4090).
- Servicio mediante `llama-server` del runtime L0xRE con plantilla Jinja (`--jinja`).
- Capacidades de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.

## Casos de uso

- Despliegue en GPU de consumo con contexto largo: el modelo esta disenado para servir hasta 262.144 tokens en tarjetas de 12 GB mediante atencion dispersa del runtime L0xRE, lo que permite procesar documentos extensos o historiales de conversacion largos en hardware asequible.
- Generacion de codigo en local con baja latencia: las mediciones de 143 tok/s en RTX 4090 sobre decodificacion de codigo lo hacen adecuado para asistentes de programacion autoalojados donde no se quiere enviar codigo a la nube.
- Prototipado de pipelines de decodificacion especulativa: sirve como caso de estudio de MTP integrado frente a drafter externo, util para equipos que evaluan tecnicas de aceleracion de inferencia.
- Evaluacion comparativa de cuantizaciones de bajo bit: permite medir el impacto de ~2-3 bpw frente a la cuantizacion nativa del modelo base en tareas de razonamiento (la suite interna reporta 124-126/150 frente a 117/150 del baseline nativo).
- Investigacion sobre atencion dispersa: al requerir el runtime L0xRE con atencion dispersa, es un banco de pruebas para estudiar el equilibrio entre longitud de contexto y memoria en GPUs limitadas.
- Servicio de un solo fichero en entornos con restricciones de almacenamiento: el formato GGUF unico de 9,5 GB simplifica el despliegue frente a configuraciones multi-fichero con drafter separado.

## Benchmarks y rendimiento

Los unicos datos disponibles son mediciones internas del autor, no comparables con leaderboards publicos.

| Metrica | Valor | Condiciones |
|---|---|---|
| Pass@1 suite interna (thinking on) | 124-126 / 150 (tres pasadas) | Suite interna no canonica, orientativa |
| Pass@1 baseline cuantizacion nativa | 117 / 150 | Misma suite interna |
| Velocidad de decodificacion (codigo) | 143,0 ± 5,7 tok/s (pico 150,8) | RTX 4090, runtime L0xRE SM89 pre-release, con drafter DFlash2-Q4 |
| Tasa de aceptacion especulativa | 0,72 | Misma configuracion |
| Longitud media de draft | 4,6 tokens | Misma configuracion |

Nota: la model card aclara que las cifras de velocidad se tomaron con el drafter DFlash2, no con el bloque MTP integrado, y que la cualificacion de `draft-mtp` standalone esta en curso. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks canonicos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGUF ocupa ~9,5 GB; la model card menciona servicio de 262.144 tokens en tarjetas de 12 GB con el modelo estandar V2 y atencion dispersa.
- GPU recomendadas: RTX 4090 (SM89) es la plataforma de cualificacion documentada; A100/H100 no se mencionan en la informacion disponible.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas de 12 GB con la configuracion de atencion dispersa del runtime L0xRE.
- Opciones de despliegue: exclusivamente el runtime L0xRE (BeeLLama) mediante `llama-server`; explicitamente no soportado en llama.cpp estandar, Ollama, LM Studio, Transformers ni SGLang.
- Parametros de arranque documentados (historicos, SM89 pre-release): `-c 32768 -b 2048 -ub 1024 -np 1 -t 8 -ngl 99 -fa on -ctk kvarn3 -ctv kvarn2 --spec-type draft-mtp --spec-draft-n-max 2 --jinja --reasoning on --reasoning-effort medium`.
- Latencia y throughput: 143 tok/s de decodificacion en RTX 4090 con drafter DFlash2; sin datos de throughput con MTP standalone ni de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| L0xRE-27b-Low-MTP (este) | 5.208.892.416 segun safetensors; descrito como 27B hibrido | 262.144 | GGUF ~9,5 GB | qwen-research-terms-derivative | Requiere runtime L0xRE; MTP integrado |
| L0xRE-27b-Low (estandar) | Mismo base | 262.144 | GGUF | qwen-research-terms-derivative | 830 MB menor; pensado para drafter externo DFlash2 |
| L0xRE-V2-27b-Low | Mismo base | 262.144 | GGUF | qwen-research-terms-derivative | Configuracion sparse/256K actual recomendada por el autor |
| Qwen/Qwen3.8-27B (base) | ~27B | 262.144 | safetensors | terminos de investigacion Qwen | Modelo original sin cuantizar; precision completa |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime L0xRE: no funciona en llama.cpp estandar, Ollama, LM Studio, Transformers ni SGLang, lo que limita la portabilidad y la integracion en stacks existentes.
- Estado de cualificacion: la ruta MTP standalone (`draft-mtp`) no forma parte de la cualificacion del runtime v0.1.6 sparse/256K; el autor recomienda consultar el repositorio antes de instalar.
- Mediciones historicas: los datos de rendimiento provienen de un runtime SM89 pre-release y se tomaron con drafter DFlash2, no con el bloque MTP integrado.
- Solo ingles: el campo de idioma declara unicamente `en`; no hay soporte multilingue documentado.
- Licencia restrictiva: derivada de los terminos de investigacion/comunidad de Qwen3.8-27B; el uso comercial puede estar limitado y requiere revisar la licencia del modelo base y las notas de terceros del runtime BeeLLama.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la evaluacion se limita a una suite interna no canonica de 150 items.
- Cuantizacion agresiva (~2-3 bpw): puede degradar calidad en tareas sensibles frente al modelo base en precision completa; la unica evidencia es la comparacion interna 124-126/150 frente a 117/150.
- Sin datos de sesgos, tool calling, agentes ni vision en la informacion proporcionada.
- Contexto largo y servicio multi-slot no estan incluidos en la cualificacion del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-27b-Low-MTP
- Modelo estandar relacionado: https://huggingface.co/YourHighnessLA/L0xRE-27b-Low
- Modelo V2 recomendado para 256K sparse: https://huggingface.co/YourHighnessLA/L0xRE-V2-27b-Low
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Repositorio del runtime L0xRE: https://github.com/seanyourhighness/L0xRE-BeeLLama-Low
- Notas de terceros: https://github.com/seanyourhighness/L0xRE-BeeLLama-Low/blob/main/THIRD-PARTY-NOTICES.md
- Directorio de licencias del runtime: https://github.com/seanyourhighness/L0xRE-BeeLLama-Low/tree/main/licenses
