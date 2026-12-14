# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada del modelo Ornith-1.5-9B, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (NPUs). No es un modelo entrenado desde cero, sino una conversion de los pesos originales de ornith-ai/Ornith-1.5-9B a un formato empaquetado en tiles de Tensix con cuantizacion de bloque en coma flotante (BFP4/BFP8), de modo que pueda cargarse directamente con el runtime tensix-runner.

El modelo base Ornith-1.5-9B se construye sobre la arquitectura Qwen3.5, con licencia Apache 2.0 en su componente upstream, y declara licencia MIT. Segun la model card, incorpora capas DeltaNet junto con atencion clasica, lo que lo situa en la familia de modelos hibridos con componentes de atencion lineal. El repositorio ocupa 9,6 GB y la carpeta empaquetada bfp4-packed concentra la totalidad de los pesos cuantizados.

La relevancia de esta ficha esta en que documenta una ruta de despliegue alternativa a las GPU convencionales: permite ejecutar un modelo de ~9B parametros en hardware Tenstorrent con una degradacion medida de 0,0545 de KL medio respecto a BF16, un dato que interesa a quienes evaluan silicio no-NVIDIA para inferencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido basado en Qwen3.5, con capas DeltaNet y atencion (segun model card) |
| Parametros totales | 9B (denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en entradas de DeltaNet, Q/K/V de atencion y MLP; BFP8 (bfloat8_b) en salidas de DeltaNet y atencion; resto en bf16 |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | MIT (modelo base); componente upstream Qwen3.5 bajo Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (tensix_pack.json, quant4.json); unpackable a bf16 |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se apoya en la arquitectura Qwen3.5, que combina mecanismos de atencion con capas DeltaNet, un tipo de capa recurrente con estado que reduce el coste computacional en secuencias largas frente a la atencion cuadratica tradicional. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La contribucion tecnica de esta version es el pipeline de cuantizacion de Xylolabs (tensix-bfp-gptq): los pesos se convierten a formatos de bloque bfloat4_b y bfloat8_b y se almacenan como bytes de tile Tensix, con una perdida medida de 0,0545 de divergencia KL media respecto al checkpoint BF16. El empaquetado preserva los valores del grid sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0). La carga requiere tensix-runner en la revision e4361257 o posterior, y existe una herramienta de desempaquetado a bf16 para su uso con Transformers.

## Capacidades

- Generacion de texto en ingles y coreano, los dos idiomas declarados en la model card.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5; no se documentan evaluaciones especificas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; el pipeline declarado es exclusivamente text-generation.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Ejecucion en NPUs Tenstorrent Tensix mediante tensix-runner, con posibilidad de desempaquetar a bf16 para Transformers.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo en aceleradores Tensix (por ejemplo, configuraciones basadas en Blackhole) usando tensix-runner, evitando la dependencia de GPU NVIDIA en entornos que ya operan silicio Tenstorrent.
- Evaluacion de cuantizacion BFP4: medir el impacto real de la cuantizacion de bloque comparando la salida del checkpoint empaquetado con el bf16 desempaquetado, usando la KL media de 0,0545 como referencia de partida.
- Prototipado de pipelines de texto en ingles y coreano: el modelo cubre generacion de texto en ambos idiomas, adecuado para tareas de redaccion, resumen o clasificacion en esos mercados linguisticos.
- Investigacion en arquitecturas hibridas: al incorporar capas DeltaNet, sirve para estudiar el comportamiento de modelos con atencion lineal en tareas de contexto largo, aunque la longitud exacta de contexto no este documentada.
- Despliegue en entornos con restricciones de memoria: el empaquetado BFP4 ocupa 9,6 GB en total, lo que reduce la huella frente a un checkpoint bf16 completo y facilita su alojamiento en nodos con memoria limitada.
- Integracion en flujos de Transformers: desempaquetar a bf16 con tensix_bfp.packed permite reutilizar el ecosistema estandar de Hugging Face para pruebas, fine-tuning ligero o comparativas con otros modelos de ~9B.

## Benchmarks y rendimiento

La model card unicamente publica la divergencia KL media respecto a BF16 para la carpeta empaquetada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| KL media a BF16 (bfp4-packed) | 0,0545 |
| Tamano empaquetado | 9,652 GB |
| Resultado destacado en Blackhole (TT-QuietBox 2) | No disponible aun (se remite a BENCHMARKS.md) |

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo esta pensado para NPUs Tensix. El repositorio ocupa 9,6 GB empaquetado, lo que da una referencia del espacio de memoria necesario en el acelerador.
- GPU recomendadas: no disponible; el formato de pesos no es cargable en GPU sin desempaquetar a bf16.
- Cabe en GPU de consumo: solo tras desempaquetar a bf16, y el tamano resultante no se especifica en la informacion proporcionada.
- Opciones de despliegue: tensix-runner (revision e4361257 o posterior) para Tensix; tensix_bfp.packed para desempaquetar a bf16 y usar con Transformers. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural:

| Aspecto | Ornith-1.5-9B (BFP4 Tensix) | Modelo base Ornith-1.5-9B | Alternativas de ~9B |
|---|---|---|---|
| Parametros | 9B (no verificado) | 9B | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | MIT | MIT | no disponible |
| Formato | Tiles Tensix BFP4/BFP8 | safetensors bf16 | no disponible |
| Hardware objetivo | NPU Tenstorrent Tensix | GPU/CPU generico | no disponible |

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce degradacion: la KL media de 0,0545 frente a BF16 implica divergencias en la distribucion de salida que pueden afectar a tareas sensibles a la precision.
- El formato empaquetado solo es cargable con tensix-runner en una revision concreta (e4361257 o posterior); versiones anteriores no son compatibles.
- Uso limitado a ingles y coreano segun la model card; el rendimiento en castellano no esta documentado y no deberia asumirse.
- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- La licencia MIT del modelo base convive con la licencia Apache 2.0 del componente upstream Qwen3.5, cuyos avisos deben conservarse (UPSTREAM_QWEN_LICENSE y NOTICE).
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de la denominacion 9B.
- No hay resultados de rendimiento en Blackhole (TT-QuietBox 2); el despliegue en esa plataforma debe validarse con BENCHMARKS.md.
- El modelo base declara contexto y datos de entrenamiento no disponibles en esta ficha; conviene consultar la model card original antes de usarlo en produccion con secuencias largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Pagina de release de Ornith-1.5: https://ornith.ai/ornith_1_5.html
