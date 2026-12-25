# tak633b/muse-glimmer-1.5-30b-ja-splash-lora

## Resumen

Muse-Glimmer-1.5-30B JA + Agent Splash LoRA (v4) es un adaptador LoRA de tipo PEFT publicado por el usuario tak633b sobre el modelo base multimodal `meta-models/Muse-Glimmer-1.5-30B`. El adaptador pesa 58,8 MB en BF16 (rank 16, alpha 32) y se aplica sobre las proyecciones `q/k/v/o_proj` de las 52 capas del modelo base, con el objetivo de reforzar el razonamiento en japones, la generacion de codigo algoritmico y el comportamiento como agente.

Su relevancia practica reside en que esta disenado como adaptador en tiempo de ejecucion (`--lora`) para el motor Splash 1.9.1+ con decodificacion especulativa DFlash-2 en Apple Silicon. El autor reporta que, combinado con cuantizaciones de 4 bits y el draft oficial INT4, logra 27/30 en su benchmark interno `hard_bench_30` con un peso total de 19,0 GB, y que con variantes GSQ-RCO IQ3_XXS o IQ2_XS cabe en Macs de 16 GB con 12,6-14,2 GB de huella total.

La ficha evalua el adaptador junto con su modelo base, ya que el LoRA por si solo no es un modelo autonomo y todas las capacidades dependen del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal del modelo base Muse-Glimmer-1.5-30B |
| Parametros totales | 58,8 MB de pesos LoRA; parametros totales del modelo base: no disponible |
| Parametros activos | No disponible (el modelo base no se describe como MoE en la informacion proporcionada) |
| Longitud de contexto | No disponible (los benchmarks citan pruebas de long-context y prompts de sistema de 2.500-3.700 caracteres, sin ventana numerica) |
| Tipos de cuantizacion | BF16 para el LoRA; el modelo base se distribuye en QAT-INT4 MLX-4bit, GSQ-RCO GGUF (IQ3_XXS, IQ2_XS) y UD-IQ3_M; draft en INT4 y BF16; KV cache `q4_gs32_zpf16` |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA); el modelo base en MLX y GGUF; repo de 0,2 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 aplicado a las proyecciones de atencion `q/k/v/o_proj` en las 52 capas del modelo base multimodal `Muse-Glimmer-1.5-30B`. El autor lo describe como un adaptador de ejecucion ("drop-in runtime adapter") para Splash 1.9.1+ con decodificacion especulativa DFlash-2, pensado para Apple Silicon y compatible con cuantizaciones MLX y GGUF del modelo base.

El entrenamiento de la version v4 usa 1.130 muestras limpias distribuidas en cinco bloques, con un proceso de descontaminacion en tres etapas (extraccion de simbolos AST, prohibicion de patrones semanticos y exclusion de terminos de memoria de evaluacion) frente a los conjuntos de evaluacion. Los bloques cubren codigo algoritmico con entrenamiento "anti-lazy", correccion de bugs en Python con doble verificacion (el codigo con bug se verifica como FAIL y la correccion como PASS), matematicas y logica con modo de razonamiento conciso, compactacion de JSON (Drexpactor con operaciones `KEEP`/`EXCERPT`/`DROP`) y memoria externa de capa 0 junto con PHOTON Sleep. La perdida de validacion pasa de 1,000 a 0,541. No se indica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

Ademas, el adaptador preserva el cambio dinamico de `reasoning_effort` (`none`, `low`, `medium`, `high`, `xhigh`) incluso con prompts de sistema largos de agentes de programacion, y el autor reporta cero fugas de caracteres CJK fuera de CP932 en todos los benchmarks evaluados.

## Capacidades

- Generacion de texto y razonamiento multimodal de entrada imagen-texto, heredados del modelo base y del pipeline declarado `image-text-to-text`.
- Generacion de codigo algoritmico en modo conciso, con un bloque de entrenamiento especifico de tipo "anti-lazy".
- Correccion de bugs en Python, con datos de entrenamiento verificados por ejecucion.
- Razonamiento matematico y logico con modo de "thinking" conmutable y control de esfuerzo (`reasoning_effort`).
- Compactacion y manipulado de JSON mediante el bloque Drexpactor (`KEEP`/`EXCERPT`/`DROP`), orientado a esquemas JSON estrictos de negocio en japones.
- Memoria externa de capa 0 y mecanismo PHOTON Sleep mediante etiquetas `sleep_memory`, para escenarios de agente con memoria persistente.
- Soporte de prompts de sistema largos de agentes de programacion (2.500-3.700 caracteres, por ejemplo pi y OpenCode) sin degradar el cambio de modo de razonamiento.
- Capacidades orientadas a agentes: el autor lo etiqueta como `agent` y evalua actualizaciones por contradiccion en contexto largo.
- Multilingue limitado a japones e ingles, con control de fugas de caracteres CJK fuera de CP932.
- Integracion con decodificacion especulativa DFlash-2 en Splash.

## Casos de uso

- Correccion automatica de bugs en Python en pipelines de CI: el adaptador incorpora un bloque entrenado con doble verificacion FAIL/PASS, por lo que puede proponer parches sobre codigo defectuoso y validarlos antes de integrarlos en el repositorio.
- Asistente de programacion local en Mac: con el modelo base en QAT-INT4 MLX-4bit y DFlash-2 el autor reporta hasta 153 t/s en codigo sin carga y 23/25 en `coding_25`; encaja en un flujo de autocompletado y revision de codigo sin conexion.
- Generacion de JSON estricto para negocio en japones: el bloque Drexpactor (`KEEP`/`EXCERPT`/`DROP`) y el resultado 4/4 en esquema JSON japones lo orientan a extraccion de campos y validacion de informes empresariales.
- Agente de codigo con prompt de sistema largo: tolera prompts de 2.500-3.700 caracteres como los de pi u OpenCode, de modo que puede operar con instrucciones extensas de rol y herramientas sin perder el control de `reasoning_effort`.
- Ejecucion en portatil de 16 GB: con GSQ-RCO IQ3_XXS o IQ2_XS y el draft INT4 la huella total baja a 12,6-14,2 GB, lo que permite desplegar un modelo de 30B con LoRA en Apple Silicon de gama media.
- Memoria y continuidad de sesion en agentes: las etiquetas `sleep_memory` y la memoria externa de capa 0 permiten conservar estado entre interacciones; el benchmark cita 6/6 en JA/MemT/Shield.
- Atualizacion de documentos con contradicciones en contexto largo: el conjunto de validacion incluye actualizaciones por contradiccion y el autor reporta 5/5, util para editar especificaciones o bases de conocimiento japonesas.
- Despliegue con decodificacion especulativa: la pareja LoRA + draft INT4 permite servir en Splash con `--language-only` y cache KV cuantizada (`q4_gs32_zpf16`), reduciendo memoria frente al draft BF16 (-3,6 GB).

## Benchmarks y rendimiento

Los datos provienen del benchmark propio del autor (`hard_bench_30`, 30 items de multiples ejes), medidos en Apple M5 Max con Splash 1.9.1 + LoRA v4 y cero fugas CJK declaradas. No son resultados de suites publicas independientes.

| Puesto | Modelo | Tamano / tier | Total (/30) | Coding (/10) | Math (/6) | Bug-Fix (/5) | Long-Ctx (/5) | JA Schema (/4) |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Glimmer 1.5 30B LoRA v4 (Think=OFF) | 19,0 GB local | 27 (90,0%) | 8 | 5 | 5 | 5 | 4 |
| 1 | claude-haiku-5-5 | Nube | 27 (90,0%) | 8 | 6 | 5 | 5 | 3 |
| 3 | gpt-6-luna | Nube | 26 (86,7%) | 8 | 6 | 4 | 5 | 3 |
| 4 | Glimmer 1.5 30B LoRA v4 (Think=ON) | 19,0 GB local | 25 (83,3%) | 7 | 5 | 5 | 5 | 3 |
| 5 | Gemma 4 26B-A4B (MLX 4-bit) | 15,0 GB local | 24 (80,0%) | 6 | 5 | 5 | 5 | 3 |
| 6 | Qwen3.6-35B-A3B (MLX 5-bit) | 22,0 GB local | 21 (70,0%) | 5 | 3 | 5 | 5 | 3 |
| 7 | Dory 2.0-4B-ja-v2 (k=4, Think=ON) | 2,69 GB local | 20 (66,7%) | 3 | 4 | 4 | 5 | 4 |
| 8 | Qwen3.5-9B (MLX 4-bit) | 5,5 GB local | 17 (56,7%) | 3 | 4 | 3 | 5 | 2 |

Comparativa de cuantizaciones (Apple M5 Max, Splash 1.9.1 + LoRA v4):

| Cuantizacion base + draft | Huella total | `coding_25` | JA/MemT/Shield | Aceptacion pico (tok/ciclo) | Mac recomendado |
| :--- | :---: | :---: | :---: | :---: | :--- |
| QAT-INT4 MLX-4bit + INT4 DFlash-2 + LoRA v4 | 19,0 GB | 23/25 (92%) | 6/6 | 11,5 (153 t/s en codigo sin carga) | 24 GB+ (mejor y mas rapido) |
| GSQ-RCO IQ3_XXS + INT4 DFlash-2 + LoRA | 14,2 GB | 23/25 (92%) | 6/6 | 8,7 | 16 GB (maxima precision) |
| GSQ-RCO IQ2_XS + INT4 DFlash-2 + LoRA | 12,6 GB | 22/25 (88%) | 6/6 | 11,5 | 16 GB (mas margen de KV) |
| UD-IQ3_M + BF16 DFlash-2 + LoRA (version previa) | 17,6 GB | 23/25 (92%) | 6/6 | 11,5 | 24 GB |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM (o memoria unificada) del conjunto LoRA + modelo base: 19,0 GB con QAT-INT4 MLX-4bit y draft INT4; 14,2 GB con GSQ-RCO IQ3_XXS y draft INT4; 12,6 GB con GSQ-RCO IQ2_XS y draft INT4; 17,6 GB con UD-IQ3_M y draft BF16.
- Recomendacion de Apple Silicon segun el autor: Mac de 24 GB o mas para el ajuste mas rapido (19,0 GB totales) y Mac de 16 GB con GSQ-RCO.
- GPU de tipo servidor (A100, H100, RTX 4090): no disponible; el autor solo documenta despliegue en Apple Silicon con Splash.
- Compatibilidad con GPU de consumo: el autor documenta Mac de 16 GB; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: Splash 1.9.1+ con `--lora`, `--language-only` y `--kv-format q4_gs32_zpf16`; el autor cita formatos MLX y GGUF para el modelo base y la etiqueta `gguf`, pero no describe comandos con llama.cpp, vLLM, Ollama ni TGI.
- Rendimiento declarado: aceptacion pico de 11,5 tok/ciclo y 153 t/s en codigo sin carga con QAT-INT4 y draft INT4; 8,7 tok/ciclo con IQ3_XXS. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en ejecucion | `hard_bench_30` (/30) | Licencia | Disponibilidad |
| :--- | :--- | :--- | :---: | :--- | :--- |
| Glimmer 1.5 30B LoRA v4 (Think=OFF) | LoRA sobre modelo local multimodal 30B | 19,0 GB | 27 (90,0%) | Apache 2.0 | Hugging Face (91 descargas, 0 likes) |
| claude-haiku-5-5 | Modelo en la nube | No aplica | 27 (90,0%) | No disponible | Solo via API |
| gpt-6-luna | Modelo en la nube | No aplica | 26 (86,7%) | No disponible | Solo via API |
| Gemma 4 26B-A4B (MLX 4-bit) | MoE local | 15,0 GB | 24 (80,0%) | No disponible en la informacion | Local |
| Qwen3.6-35B-A3B (MLX 5-bit) | MoE local | 22,0 GB | 21 (70,0%) | No disponible en la informacion | Local |
| Dory 2.0-4B-ja-v2 (Think=ON) | Modelo japones pequeno | 2,69 GB | 20 (66,7%) | No disponible en la informacion | Local |

La comparativa se limita al benchmark del propio autor; no hay datos de terceros. Frente a los modelos en la nube, la ventaja es la ejecucion local con licencia Apache 2.0; frente a Gemma 4 y Qwen3.6, el autor reporta superioridad en el eje de codigo (8/10 frente a 6/10 y 5/10) y en esquema JSON japones (4/4 frente a 3/4).

## Limitaciones y advertencias

- Los benchmarks son internos y autoinformados por el autor (`hard_bench_30`, `coding_25`, 25-30 items); no hay validacion independiente ni resultados en suites publicas como MMLU o HumanEval.
- Todos los resultados de rendimiento se miden en Apple M5 Max con Splash 1.9.1; no hay datos de velocidad ni de calidad en GPUs NVIDIA, vLLM o llama.cpp.
- El adaptador solo cubre japones e ingles; otros idiomas no estan soportados y la evaluacion de fugas CJK fuera de CP932 es un indicador proprio del autor.
- El LoRA no es autonomo: requiere el modelo base `meta-models/Muse-Glimmer-1.5-30B` y, para reproducir los numeros citados, el draft `Muse-Glimmer-1.5-30B-INT4-assistant` y el motor Splash.
- La implementacion de `reasoning_effort` depende del runtime; no se describe su comportamiento fuera de Splash.
- La licencia Apache 2.0 del adaptador es permisiva, pero el modelo base y las cuantizaciones de terceros (por ejemplo ISTA-DASLab GSQ-RCO) tienen sus propias condiciones, no verificadas en la informacion disponible.
- El adaptador incluye un bloque de memoria externa y etiquetas `sleep_memory`; su uso en produccion puede requerir gestion adicional del estado entre sesiones.
- El autor reporta 5/5 en correccion de bugs y 5/5 en contradicciones en contexto largo con muestras pequenas, por lo que son estimaciones con alta varianza.
- No hay informacion sobre sesgos, tasas de alucinacion, datos de entrenamiento del modelo base ni longitudes de contexto nominales.

## Enlaces

- Adaptador LoRA: https://huggingface.co/tak633b/muse-glimmer-1.5-30b-ja-splash-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Draft especulativo INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Cuantizacion QAT-INT4 MLX-4bit: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Cuantizaciones GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Motor Splash: https://github.com/incoai/splash
