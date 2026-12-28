# xabarquti/Qwen2.5-0.5B-Instruct-zLLM

## Resumen

Qwen2.5-0.5B-Instruct-zLLM es un checkpoint cuantizado en un unico fichero `.zllm` (formato v1) derivado de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario xabarquti. Se obtiene mediante cuantizacion sin QAT combinando SmoothQuant, rotacion Walsh-Hadamard por bloques de 128 (`H_128`), GPTQ bit-plane de 3 planos (`bp3`, 3,125 bits en las capas FFN) y atencion INT4 con grupos de 32. El resultado pesa 296,38 MiB (unos 292 MiB de VRAM) y mantiene paridad exacta bit a bit con el modelo original en decodificacion codiciosa, segun el autor.

Su proposito principal no es la generacion autonoma, sino actuar como modelo borrador (`--draft`) en decodificacion especulativa sin perdida para la familia Qwen2.5-Instruct-zLLM de 1.5B, 3B y 7B. Segun la model card, esta combinacion eleva la velocidad de decodificacion en una RTX 4050 de 6 GB hasta 206,6 tok/s con el modelo de 1.5B, 124,7-140,4 tok/s con el de 3B y 64,8-102,5 tok/s con el de 7B, siempre con paridad codiciosa exacta.

Es relevante porque demuestra un flujo de cuantizacion e inferencia que permite ejecutar modelos de la familia Qwen2.5 de hasta 7B a decenas de tokens por segundo en GPUs de consumo de gama media, algo poco habitual con cuantizacion agresiva. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5-0.5B-Instruct |
| Parametros totales | ~0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | SmoothQuant + Walsh-Hadamard H_128 + GPTQ bit-plane bp3 (3,125 bits en FFN) + atencion INT4 con grupos de 32 |
| Idiomas soportados | No disponibles (heredados de Qwen2.5, sin detallar en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.zllm` v1 (fichero unico), 296,38 MiB |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 0,5 mil millones de parametros. El checkpoint publicado no se entrena con QAT: la cuantizacion es "zero-QAT", es decir, se aplica directamente sobre los pesos del modelo base. El pipeline de conversion combina tres tecnicas: SmoothQuant para equilibrar las escalas de activaciones y pesos, una rotacion Walsh-Hadamard por bloques de 128 elementos (`H_128`) que dispersa valores atipicos antes de cuantizar, y GPTQ con representacion bit-plane de 3 planos (`bp3`) equivalente a 3,125 bits en las capas FFN. Las capas de atencion usan cuantizacion INT4 con grupos de 32.

Segun la model card, la conversion completo en 162,1 s en una RTX 4050 de 6 GB con un pico de VRAM de 0,436 GiB. El modelo no se ha reentrenado ni afinado: se destruye la informacion de pesos del original dentro de la representacion discretizada. La model card declara paridad "100% token-for-token bit-exact greedy" respecto al modelo de referencia cuando se usa como borrador en decodificacion especulativa.

## Capacidades

- Generacion de texto en el rol de modelo borrador para decodificacion especulativa con objetivos Qwen2.5-1.5B/3B/7B-Instruct-zLLM.
- Decodificacion especulativa sin perdida: paridad bit a bit con el modelo objetivo en modo codicioso (segun el autor).
- Ejecucion autonoma en modo chat mediante `zllm-run`.
- Herencia de las capacidades instruccionales de Qwen2.5-0.5B-Instruct (razonamiento basico, generacion de codigo corto, matematicas elementales), aunque no se listan explicitamente en la model card.
- No se documenta soporte de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- **Aceleracion de inferencia local de Qwen2.5-7B en GPU de consumo**: usar este checkpoint como borrador (`--draft qwen2.5-0.5b-h128-gptq-bp3.zllm --draft-k 5`) permite alcanzar hasta 102,5 tok/s en una RTX 4050 de 6 GB, con paridad exacta respecto al modelo de 7B.
- **Servidor de chat de baja latencia en hardware modesto**: con el modelo de 1.5B como objetivo se alcanzan 206,6 tok/s, lo que permite servir conversaciones multi-turno casi en tiempo real en una unica GPU de 6 GB.
- **Compilacion de pipelines de evaluacion reproducibles**: al ser un unico fichero `.zllm` con un runtime determinado, simplifica la distribucion y fijacion de versiones del artefacto cuantizado en entornos de investigacion.
- **Generacion de codigo asistida en estacion de trabajo**: emparejado con Qwen2.5-3B/7B-zLLM como objetivo, sirve para completar codigo en editores locales con respuestas por debajo del segundo.
- **Investigacion sobre decodificacion especulativa**: el checkpoint permite comparar tasas de aceptacion de borradores cuantizados frente a borradores en precision completa, dado que la paridad codiciosa esta documentada.
- **Prototipos de agentes con presupuesto de VRAM reducido**: con 1.728 MiB totales para la pareja 3B+0.5B, es posible desplegar cadenas de herramientas ligeras en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de velocidad del sistema especulativo:

| Sistema | Velocidad declarada | VRAM total | Paridad |
|---|---|---|---|
| 1.5B + 0.5B (RTX 4050 6 GB) | Hasta 206,6 tok/s | No disponible | 100% bit-exact |
| 3B + 0.5B (RTX 4050 6 GB) | 124,7 - 140,4 tok/s | 1.728 MiB | 100% bit-exact |
| 7B + 0.5B (RTX 4050 6 GB) | 64,8 - 102,5 tok/s | 3.993 MiB | 100% bit-exact |

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 292 MiB para el checkpoint borrador aislado (fichero de 296,38 MiB).
- Conversion: 0,436 GiB de pico de VRAM y 162,1 s en una RTX 4050 de 6 GB.
- Cabe comodamente en cualquier GPU de consumo con al menos 1 GB libre; la model card verifica RTX 4050 de 6 GB.
- Despliegue: exclusivamente mediante el runtime `zllm-run` (repositorio https://github.com/MuhammadSadiyev/zllm, compilado con `make build`). No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.zllm` es propio.
- Modo de ejecucion: parametros `--gpu`, `--chat`, `--steps 128`, `--prompt`; como borrador, `--draft`, `--draft-k 5`, `--lm-tiles 512`, `--pin-tokens 8192`.
- Latencia y throughput: ver la tabla de benchmarcks de rendimiento del sistema especulativo; no se publican metricas aisladas del borrador.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. No se detallan caracteristicas de otras alternativas cuantizadas (como variantes GGUF/INT4 de Qwen2.5-0.5B-Instruct) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La cuantizacion bp3 en FFN (3,125 bits) y INT4 en atencion implica perdida de calidad potencial aunque el autor declare paridad codiciosa; no se han publicado evaluaciones de perplejidad del checkpoint 0.5B (si de los modelos mayores de la familia).
- El formato `.zllm` solo lo soporta el runtime `zllm-run`; no es portable a ecosistemas estandar (llama.cpp, vLLM, transformers) sin herramienta de conversion no documentada.
- No hay datos sobre sesgos, idiomas soportados ni riesgos de alucinacion en la model card; se heredan las limitaciones conocidas de Qwen2.5-0.5B-Instruct, que no se especifican.
- Uso comercial permitido por licencia Apache 2.0 del modelo base; se debe verificar la licencia del runtime zLLM, que no aparece en la informacion.
- El numero de descargas (0) y likes (0) indica un artefacto muy reciente (28 de diciembre de 2026) sin validacion externa.
- Como borrador especulativo, la tasa de aceptacion depende de la temperatura; la paridad bit a bit solo esta garantizada en decodificacion codiciosa.
- No se documenta longitud de contexto ni capacidad multilingue; no debe asumirse soporte de contextos largos sin verificar el modelo base.

## Enlaces

- https://huggingface.co/xabarquti/Qwen2.5-0.5B-Instruct-zLLM
- https://huggingface.co/xabarquti/Qwen2.5-1.5B-Instruct-zLLM
- https://huggingface.co/xabarquti/Qwen2.5-3B-Instruct-zLLM
- https://huggingface.co/xabarquti/Qwen2.5-7B-Instruct-zLLM
- https://github.com/MuhammadSadiyev/zllm
