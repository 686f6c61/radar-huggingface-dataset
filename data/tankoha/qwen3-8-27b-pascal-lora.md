# Tankoha/qwen3.8-27b-pascal-lora

## Resumen

`Tankoha/qwen3.8-27b-pascal-lora` es un adaptador LoRA en formato GGUF para llama.cpp que enseña a Qwen3.8-27B cinco dialectos de Pascal: Free Pascal en modo `objfpc`, Free Pascal en modo `delphi`, Unleashed Pascal (`{$mode unleashed}`), RemObjects Oxygene y Embarcadero Delphi (aproximado mediante FPC). Lo desarrolla el usuario Tankoha y se distribuye bajo licencia Apache-2.0.

El adaptador no es un modelo completo: pesa unos 158 MB por fichero y debe aplicarse sobre el GGUF Q4_K_M de `qwen3.8:27b` de Ollama. Su relevancia radica en que ataca un nicho poco cubierto por los modelos generalistas —la generación de código Pascal en variantes dialectales— y lo hace con un conjunto de datos verificado por compilación y ejecución, además de un entrenador QLoRA escrito íntegramente en Free Pascal sobre libtorch (`tch-fpc`).

El repo ocupa 0,3 GB e incluye dos checkpoints (`v12-2205`, recomendado, y `2396`). La evaluación del autor sobre 320 tareas muestra una mejora del 29 % al 51 % de aciertos con razonamiento activado respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 32, escala 2) sobre Qwen3.8-27B; 208 adaptadores, 416 tensores en fp32 |
| Parametros totales | No disponible (el adaptador tiene 158.363.872 bytes por fichero; el modelo base es de 27B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens en la configuracion de ejemplo de `llama-server`; evaluado a 80k en Ollama |
| Tipos de cuantizacion | Base Q4_K_M (obligatoria segun el autor); tensores adaptados en fp32 y Q8_0 al fusionar |
| Idiomas soportados | Ingles y japones (etiquetas de la model card); el dominio de especializacion es codigo Pascal |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas de atencion lineal y atencion completa del modelo base: `attn_qkv`, `attn_gate` y `ssm_out` en los bloques de atencion lineal, y `attn_q`, `attn_k`, `attn_v` y `attn_output` en los bloques de atencion completa. La cabeza de borrador MTP (`blk.64`) no se adapta, lo que explica la caida de velocidad observada. El entrenamiento se hizo con QLoRA sobre la base Q4_K_M, con computo en bf16, en dos tarjetas AMD Radeon de 16 GB con ROCm, rank 16, alpha 32, learning rate 1e-4, warm-up de 50, batch efectivo de 2, hasta 2.048 tokens por muestra y 2 epocas.

Los datos provienen de `Tankoha/pascal-dialects-sft-v1`: cada muestra fue compilada y ejecutada con el compilador de su dialecto y su salida coincidia con la esperada. El checkpoint `v12-2205` usa la configuracion `v1.2` con 4.800 muestras de entrenamiento y 255 de validacion (perdida de validacion 0,1158) y 2.205 actualizaciones; elimina 444 muestras con fugas de memoria y 5 con errores de memoria, y anade 85 muestras de clases y `match` de Unleashed verificadas. El checkpoint `2396` usa `v1` con 5.147 muestras de entrenamiento, 272 de validacion y perdida de validacion que baja de 0,2501 a 0,1156. Las dos perdidas no son comparables entre si porque los conjuntos de validacion difieren.

## Capacidades

- Generacion de codigo Pascal en cinco dialectos: Free Pascal `objfpc`, Free Pascal `delphi`, Unleashed Pascal, RemObjects Oxygene y Delphi aproximado con FPC.
- Razonamiento con modo de pensamiento activable y desactivable (etiquetas think), evaluado en ambos modos.
- Soporte de tool calling mediante `--jinja` en `llama-server`; la comprobacion de tool calls da 20/20 en casi todas las configuraciones.
- Capacidad multimodal heredada del modelo base: el proyector de vision (`sha256-ac3714bf…`) es opcional y se carga con `--mmproj`.
- Decodificacion especulativa con borrador MTP (`--spec-type draft-mtp --spec-draft-n-max 4`), aunque la cabeza de borrador no esta adaptada.
- Capacidades multilingues limitadas a ingles y japones segun la model card; el foco funcional es el codigo.
- Integracion con llama.cpp mediante `llama-server`; Ollama 0.40.13 ya no permite crear modelos con adaptadores LoRA.

## Casos de uso

- Migracion de codigo Delphi a Free Pascal: el adaptador conoce las diferencias entre `delphi` y `objfpc` y puede reescribir unidades manteniendo la semantica del compilador destino.
- Generacion de codigo Oxygene para proyectos .NET: la evaluacion del autor pasa de 3/80 a 46/80 aciertos con razonamiento activado, lo que lo hace util para prototipado en ese dialecto.
- Asistencia en proyectos Free Pascal legacy: autocompletado y refactorizacion en bases de codigo `objfpc` donde los modelos generalistas fallan mas.
- Ensenanza de dialectos Pascal: el modelo puede explicar diferencias sintacticas entre `{$mode unleashed}`, `objfpc` y Delphi con ejemplos compilables.
- Pipelines de CI para validacion de codigo generado: combinado con `llama-server --jinja`, se puede integrar en un flujo que compile y ejecute las respuestas antes de aceptarlas, replicando el criterio de evaluacion del autor.
- Analisis de codigo con vision: cargando el proyector opcional, el modelo puede leer capturas de IDE o diagramas y generar el Pascal correspondiente.
- Generacion de pruebas unitarias en Pascal: el adaptador produce codigo que compila y ejecuta, requisito para tests automatizados en FPC.

## Benchmarks y rendimiento

Evaluacion del autor sobre 320 prompts (80 por dialecto, separados del entrenamiento), con dos semillas por prompt y modo de pensamiento activado y desactivado. "Aprobado" significa que la salida compilo y coincidio con la esperada.

| Dialecto | On, base | On, 2396 | On, v12-2205 | Off, base | Off, 2396 | Off, v12-2205 |
|---|---|---|---|---|---|---|
| objfpc | 34 | 38 | 34 | 24 | 29 | 31 |
| FPC `delphi` | 35 | 37 | 39 | 20 | 34 | 28 |
| Unleashed | 22 | 46 | 45 | 16 | 41 | 39 |
| Oxygene | 3 | 39 | 46 | 0 | 39 | 34 |
| **Total / 320** | **94 (29 %)** | **160 (50 %)** | **164 (51 %)** | 60 (19 %) | 143 (45 %) | 132 (41 %) |
| Delphi (aprox., / 80) | 27 | 42 | 42 | 23 | 41 | 35 |
| Tool-call check / 20 | 20 | 20 | 20 | 20 | 19 | 20 |

Otros datos de la evaluacion:

- Frente a la base con pensamiento activado: `2396` pasa 93 prompts de fallo a acierto y 27 al contrario; `v12-2205`, 102 y 32 (sign test p < 0,0001 en ambos).
- `v12-2205` frente a `2396`: con pensamiento activado, 48 arriba y 44 abajo (p = 0,76); desactivado, 44 arriba y 55 abajo (p = 0,32). Ninguna diferencia es significativa.
- Regresion en Python (HumanEval, 164 tareas x 2 semillas, pensamiento activado): base 326/328; `2396` 322/328 (0 arriba, 4 abajo, p = 0,125); `v12-2205` 320/328 (0 arriba, 6 abajo, p = 0,031).
- Velocidad de `2396`: 0,875 respecto a la base (aceptacion del borrador MTP de 0,795 a 0,689, porque la cabeza de borrador no se adapto).
- Fidelidad de `2396` en `llama-server` frente al forward del entrenador: media de |Δ log-prob| sobre el top 10 de 0,081, similar a la diferencia entre frameworks sin adaptador (0,075).

## Requisitos de hardware

- El autor indica que la base con el adaptador cabe en dos tarjetas de 16 GB con contexto de 128k y las 66 capas en GPU.
- El entrenamiento se hizo en dos AMD Radeon de 16 GB con ROCm, lo que da una referencia del minimo practico.
- El modelo base Q4_K_M ocupa 16.810.714.464 bytes (unos 15,7 GiB) mas el adaptador de 158 MB; el proyector de vision es opcional.
- Opciones de despliegue: `llama-server` de llama.cpp (recomendado, con `--jinja`, `--lora`, `--mmproj`, `-ngl 99`, `-c 131072` y `--spec-type draft-mtp`). Ollama 0.40.13 ya no permite crear modelos con adaptadores LoRA.
- Throughput estimado: 0,875 del modelo base con el adaptador `2396` y decodificacion especulativa MTP.
- No se dispone de datos de latencia absoluta ni de pruebas en GPU consumer NVIDIA.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en Pascal | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B (base, Q4_K_M) | Modelo completo | 27B (segun nombre) | 131k en llama-server | 94/320 con pensamiento (29 %) | Apache-2.0 |
| `qwen-pascal-2396.lora.gguf` | LoRA sobre Qwen3.8-27B | Adaptador de 158 MB | 131k | 160/320 (50 %) | Apache-2.0 |
| `qwen-pascal-v12-2205.lora.gguf` | LoRA sobre Qwen3.8-27B | Adaptador de 158 MB | 131k | 164/320 (51 %) | Apache-2.0 |

No se han identificado en la informacion disponible otros adaptadores LoRA publicos especializados en dialectos Pascal para comparar.

## Limitaciones y advertencias

- El adaptador solo se ha probado con el GGUF Q4_K_M de `qwen3.8:27b` de Ollama; otras cuantizaciones de la misma base pueden funcionar pero no estan testadas.
- La version `2396` se entreno con datos sin verificar fugas de memoria y a veces genera codigo con fugas; la version `v12-2205` corrige esto y es la recomendada por el autor.
- Regresion medible en Python: `v12-2205` baja de 326/328 a 320/328 en HumanEval con pensamiento activado (p = 0,031), por lo que el adaptador degrada ligeramente capacidades fuera de Pascal.
- La cabeza de borrador MTP no se adapta, lo que reduce la velocidad de decodificacion especulativa a 0,875 de la base.
- Delphi se aproxima con FPC, no con el compilador real de Embarcadero; los resultados en ese dialecto son una aproximacion.
- Las respuestas de Oxygene de `v12-2205` se ejecutaron con .NET 10.0.16 y las demas columnas con 10.0.15, aunque el autor verifico que el procedimiento sobre `2396` reproduce exactamente sus resultados originales (115 de 115).
- El modelo hereda los sesgos y el riesgo de alucinacion de Qwen3.8-27B; no hay evaluacion de sesgos en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el compilador destino (FPC, Delphi, Oxygene) tienen sus propias condiciones que deben revisarse por separado.
- El adaptador no es un modelo autonomo: requiere descargar el base de 15,7 GiB y el proyector de vision opcional.
- La model card esta truncada en la seccion de fugas de memoria, por lo que puede haber advertencias adicionales no visibles.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Tankoha/qwen3.8-27b-pascal-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Tankoha/pascal-dialects-sft-v1
- Entrenador QLoRA en Free Pascal: https://github.com/tankoha/tch-fpc
- Modelo base en Ollama: `ollama pull qwen3.8:27b`
