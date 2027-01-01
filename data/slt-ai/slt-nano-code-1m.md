# SLT-AI/SLT-NANO-CODE-1M

## Resumen

SLT-NANO-CODE-1M es un modelo experimental de autocompletado de codigo Python de escala ultracompacta (984.864 parametros en total) desarrollado por SLT-AI y entrenado desde cero sobre una arquitectura Llama (LlamaForCausalLM, preset deep_9l). Su proposito no es competir con LLM de codigo de gran tamano, sino servir como banco de pruebas controlado para estudiar recetas de entrenamiento eficientes en regimen de bajo computo y para ejecutar inferencia en CPU o dispositivos edge.

El modelo emplea una arquitectura densa tipo Llama con 9 capas, hidden_size de 96, MQA (3 cabezas de query y 1 de clave-valor), RMSNorm, SwiGLU y RoPE, con tokenizador ByteLevel BPE de vocabulario 1024. La ventana de contexto es de 512 tokens, suficiente para el escenario previsto: generacion de continuaciones cortas de codigo (15-48 tokens) a partir de un prefijo Python.

Su relevancia actual es metodologica: documenta de forma transparente un pipeline completo de entrenamiento from-scratch con datos filtrados por AST, deduplicacion, regla de regularizacion z_loss y un schedule WSD en dos etapas (Stage 1 broad + Stage 2 high-quality con decaimiento coseno), alcanzando un val_hq loss de 1,1687 (PPL 3,22) tras 4.557 pasos y 298,65 millones de tokens procesados en 21 minutos. Ademas, se publican versiones GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (RoPE, RMSNorm, SwiGLU, MQA) |
| Parametros totales | 984.864 (886.560 en capas transformer, 98.304 en embeddings atados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible en la model card; existen versiones GGUF en repo separado |
| Idiomas soportados | code (Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3,77 MB) y GGUF (repo SLT-AI/SLT-NANO-CODE-1M-GGUF) |

Otros datos tecnicos: hidden_size 96, intermediate_size 256, 9 capas, 3 cabezas Q / 1 cabeza KV (head_dim 32), tie_word_embeddings=True, vocab_size 1024, tokenizador ByteLevel BPE con add_prefix_space=False y use_regex=True.

## Arquitectura y entrenamiento

Arquitectura transformer densa estilo Llama con 9 capas, hidden_size 96, intermediate_size 256, Multi-Query Attention (3 cabezas de query y 1 de KV, head_dim 32) y embeddings atados de vocabulario 1024. El dimensionado corresponde al preset interno "deep_9l" del autor. El tokenizador es ByteLevel BPE con regex y sin prefijo de espacio.

El entrenamiento se realizo from-scratch en 21,05 minutos, con 4.557 pasos de optimizador (batch 128 x seq_len 512) y 298.647.552 tokens vistos. Se uso un schedule WSD en dos fases: Stage 1 con learning rate constante sobre datos amplios (codeparrot/codeparrot-clean y codeparrot/codeparrot-clean-valid tras filtro AST y deduplicacion), y Stage 2 con decaimiento coseno sobre bloques Python de alta calidad (flytech/python-codes-25k, Vezora/Tested-143k-Python-Alpaca, iamtarun/python_code_instructions_18k_alpaca, sahil2801/CodeAlpaca-20k, nickrosh/Evol-Instruct-Code-80k-v1 y parte del top de Stage 1). Como regularizacion se aplicaron z_loss=1e-4, inicializacion escalada por profundidad (0,02/sqrt(2L)) y weight_decay=0,1. Resultado: val_hq loss 1,1687 / PPL 3,22 y val_broad loss 2,0312. No se mencionan RLHF ni DPO, coherente con su naturaleza de modelo base de autocompletado.

## Capacidades

- Generacion de continuacion de codigo Python a partir de un prefijo (tarea stated: code completion).
- Modo base, no chat ni instruct: no responde a preguntas en lenguaje natural.
- Generacion greedy con penalizacion de repeticion (1,05 recomendada) y truncado por bloque (\n\n) para evitar bucles.
- Se recomienda uso con ventanas cortas (15-48 tokens generados) y temperatura baja.
- No dispone de tool calling, function calling ni capacidades de agentes.
- Sin capacidades de vision, audio ni thinking mode.
- Idiomas soportados: code (United Python); no multilingue.
- Sin capacidades de razonamiento explicito ni multi-step.

## Casos de uso

- Prototipado de autocompletado en entornos de bajo recurso: el modelo puede servir para validar pipelines de editor completo en CPU o dispositivos edge, dado que el archivo model.safetensors ocupa 3,77 MB y la ventana de 512 tokens cubre funciones pequenas.
- Investigacion en recetas de entrenamiento: proporciona una referencia reproducible de schedule WSD en dos fases, filtrado AST y regularizacion z_loss para estudios de escalado en regimen de ~1M parametros.
- Docencia y demostraciones tecnicas: permite ensenar el funcionamiento interno de un LlamaForCausalLM de 984K parametros generando continuaciones sobre prompts como "def add(a, b):\n", sin coste de GPU.
- Pruebas unitarias de infraestructura: util como smoke test para validar integraciones con transformers, text-generation-inference, endpoints compatibles o llama.cpp con GGUF, por su rapida carga y bajo peso.
- Generacion de plantillas repetitivas de codigo Python: completar esqueletos de funciones triviales o cabeceras boilerplate en pipelines internos donde se tolera calidad baja pero se prioriza latencia y coste cero.
- Comparacion de cuantizaciones: con la version GGUF disponible, sirve para comparar fidelidad numerica entre cuantizaciones en un modelo muy pequeno donde las diferencias son rapidamente medibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Unicos datos de evaluacion aportados en la model card: val_hq loss 1,1687 (PPL 3,22) y val_broad loss 2,0312.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 5 MB en fp32 (3,77 MB de safetensors); con GGUF internamente ocupa del orden de 1-2 MB segun cuantizacion.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX serie 20/30/40, incluso integradas) es mas que suficiente. Tambien funciona en CPU.
- Cabe en GPU consumer y en cualquier dispositivo edge con unos pocos MB de memoria libre (incluyendo microcontroladores con runtime de llama.cpp, segun la model card no se especifica, pero es coherente con el tamano).
- Opciones de despliegue: transformers (referencia oficial), llama.cpp mediante GGUF del repo SLT-AI/SLT-NANO-CODE-1M-GGUF, text-generation-inference (tag text-generation-inference en el Hub) y endpoints compatibles con la API de text-generation (endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Categoria |
|---|---|---|---|---|---|
| SLT-NANO-CODE-1M | 984.864 | 512 | Apache 2.0 | HF + GGUF | base code completion �Python, from scratch |
| Alternativas de ~1M parametros especificas para codigo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos coding LLM convencionales (multi-billones de parametros) | no comparables en escala | no comparable | variable | variable | fuera de categoria |

No se identifican en la informacion proporcionada modelos comparables directos de escala ~1M parametros especializados en autocompletado de Python; la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Escala ~1M parametros: genera unicamente continuaciones simples de sintaxis Python; no puede resolver tareas multi-archivo ni razonamiento complejo.
- Modelo base, no instruct/chat: no responde preguntas, no da explicaciones en lenguaje natural.
- Riesgo de repeticion: en generaciones largas sin truncado por bloque tiende a entrar en bucles de lineas repetidas o a desviarse de la logica del prompt.
- Ventana de contexto 512 tokens: insuficiente para archivos grandes o conversaciones multi-turno.
- Alto riesgo de alucinacion de codigo por la baja capacidad parametrica; no apto para produccion sin validacion humana o test ejecutables.
- Idiomas: unicamente code (Python); sin soporte de lenguaje natural.
- Licencia Apache 2.0: uso comercial permitido con atribucion y sin garantias; revisar obligaciones de redistribucion.
- Modelo experimental sin descargas ni likes al momento de esta ficha; commit inicial del 2026-12-31, sin ecosistema de evaluacion externo publicado.
- Se recomienda usar temperature baja o greedy y truncado por \n\n, tal como indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/SLT-AI/SLT-NANO-CODE-1M
- Version GGUF: https://huggingface.co/SLT-AI/SLT-NANO-CODE-1M-GGUF
- Datasets citados en el entrenamiento (reference en la model card):
  - https://huggingface.co/datasets/codeparrot/codeparrot-clean
  - https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
  - https://huggingface.co/datasets/flytech/python-codes-25k
  - https://huggingface.co/datasets/Vezora/Tested-143k-Python-Alpaca
  - https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
  - https://huggingface.co/datasets/sahil2801/CodeAlpaca-20k
  - https://huggingface.co/datasets/nickrosh/Evol-Instruct-Code-80k-v1
