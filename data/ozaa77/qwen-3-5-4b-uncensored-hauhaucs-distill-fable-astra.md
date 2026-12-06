# ozaa77/Qwen-3.5-4B-Uncensored-HauhauCS-Distill-Fable-Astra

## Resumen

Qwen-3.5-4B-Uncensored-HauhauCS-Distill-Fable-Astra es un fine-tune experimental de Qwen3.5-4B desarrollado por el usuario independiente ozaa77 dentro de la serie Cogito 0.9. Parte del checkpoint HauhauCS, una variante de Qwen3.5-4B sometida a abliteration (eliminacion del comportamiento de rechazo), sobre la que se aplica un SFT con LoRA para destilar trazas de razonamiento de los profesores Fable 5.1 y Astra. El objetivo es transferir un estilo de razonamiento paso a paso de horizonte largo a un backbone de 4B que ya no presenta rechazos.

El modelo conserva la arquitectura hibrida Mamba2 + Transformer del Qwen3.5 original, con 4.205.751.296 parametros y una ventana de contexto de 262.144 tokens. Se distribuye como checkpoint unico con los pesos LoRA ya fusionados en la base abliterada, en formato safetensors y bajo licencia Apache-2.0. La model card lo posiciona como herramienta para asistencia local de razonamiento, matematicas y codigo, escritura creativa para adultos e investigacion sobre la interaccion entre destilacion y checkpoints sin rechazo.

Su relevancia radica en dos factores: por un lado, explora si el SFT sobre trazas de razonamiento reintroduce comportamiento de rechazo en un modelo abliterado; por otro, demuestra que un modelo de 4B con 262K de contexto puede ejecutarse en una sola GPU de consumo. Es un artefacto de experimentacion, no un modelo de produccion, y el propio autor lo enmarca como parte de una serie de pruebas personales sin financiacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + Transformer (causal, conversacional) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (la model card menciona conversion a GGUF/MLX como uso downstream, sin detallar variantes) |
| Idiomas soportados | Ingles (datos de fine-tuning solo en ingles; comportamiento multilingue heredado sin probar) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura hibrida Mamba2 + Transformer de Qwen3.5, que combina capas de espacio de estados con atencion clasica para reducir el coste computacional en contextos largos. Sobre el checkpoint base Qwen3.5-4B se aplico primero una abliteration que elimina el comportamiento de rechazo, dando lugar a la variante HauhauCS de DreamFast. Posteriormente, ozaa77 aplico un SFT con LoRA (mediante TRL sobre una ruta de carga optimizada con Unsloth) y fusiono los pesos resultantes en la base abliterada para publicar un unico checkpoint listo para ejecutar.

Los datos de entrenamiento provienen de tres conjuntos: ozaa77/Cogito-0.9-qwen-sft-mix (subconjuntos Fable y Astra), MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x y guell00/Astra-COT-40K. Se trata exclusivamente de conversaciones con trazas de razonamiento destiladas: codigo agentico y razonamiento multi-paso generados por Fable 5.1 en esfuerzo maximo, mas conversaciones de chain-of-thought de Astra. No se documento el numero total de tokens de entrenamiento ni la composicion exacta del dataset. No se aplico RLHF ni DPO despues del SFT; la model card indica que no se anadio safety fine-tuning tras la abliteration. La plantilla de chat es la de Qwen3.5, con conmutador `enable_thinking` y etiquetas think para las trazas de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de razonamiento paso a paso.
- Razonamiento multi-paso y chain-of-thought explicito mediante etiquetas think, activable con `enable_thinking`.
- Codigo agentico: el entrenamiento incluye trazas de codificacion generadas por Fable 5.1 en esfuerzo maximo.
- Matematicas y resolucion de problemas, segun el uso directo declarado en la model card.
- Comportamiento sin rechazo (abliterated): responde a peticiones que Qwen3.5-4B rechazaria.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Soporte de fine-tuning posterior con LoRA, DPO o GRPO sobre el checkpoint.
- Capacidad multimodal de vision heredada del pipeline image-text-to-text, aunque la model card trunca la seccion de vision y no la documenta; se considera no verificada tras el fine-tuning.
- No se documenta soporte explicito de tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Asistente local de razonamiento y matematicas: un operador puede desplegar el modelo en una GPU de consumo para resolver problemas paso a paso, aprovechando las trazas think y el contexto de 262K para mantener el historial completo de una sesion de trabajo.
- Ayuda a la programacion en local: el modelo fue destilado sobre trazas de codigo agentico, por lo que puede generar y explicar fragmentos de codigo en un entorno sin conexion, adecuado para prototipado personal.
- Escritura creativa y roleplay para adultos: el comportamiento sin rechazo es el proposito declarado para ficcion y narrativa, con moderacion delegada a una capa externa de system prompt.
- Investigacion sobre destilacion y abliteration: sirve como caso de estudio para medir si el SFT sobre trazas de razonamiento reintroduce rechazos en un checkpoint abliterado y cuanto rendimiento se conserva.
- Experimentacion con arquitecturas hibridas Mamba-atencion: permite probar en una sola GPU de consumo un modelo de 4B con 262K de contexto, util para evaluar latencia y uso de memoria frente a transformers puros.
- Base para fine-tuning posterior: el checkpoint acepta LoRA, DPO o GRPO de forma estandar, lo que lo convierte en punto de partida para sistemas de persona o roleplay con moderacion externa.
- Evaluacion comparativa de profesores: como baseline en estudios que comparan trazas de destilacion sobre backbones censurados frente a no censurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; el checkpoint base HauhauCS incluye "Benchmark" en su nombre, pero no se aportan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB en una GPU de 12 GB o superior.
- Cuantizacion a 8 bits: en torno a 4,5-5 GB de pesos; a 4 bits, en torno a 2,5-3 GB, aunque las variantes GGUF/MLX no estan publicadas en el repo y habria que generarlas.
- GPU recomendadas: para BF16, RTX 4090, RTX 3090, A100 o H100; para cuantizacion 4-8 bits, RTX 4070 Ti, RTX 4080 o GPUs de 8-12 GB.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas en BF16 y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servido; llama.cpp, Ollama y LM Studio tras conversion a GGUF; MLX para Apple Silicon. La model card menciona explicitamente GGUF/MLX como uso downstream.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-3.5-4B-Uncensored-HauhauCS-Distill-Fable-Astra | 4,2B | 262.144 | Hibrida Mamba2 + Transformer | Apache-2.0 | Abliterado y destilado en razonamiento; solo ingles; 0 descargas |
| Qwen/Qwen3.5-4B | 4,2B | 262.144 | Hibrida Mamba2 + Transformer | Apache-2.0 | Base original con rechazos y safety tuning; multilingue |
| DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark | 4,2B | 262.144 | Hibrida Mamba2 + Transformer | Apache-2.0 | Base abliterada sin destilacion de razonamiento |
| ozaa77/Cogito-0.9-qwen-sft-adapter | 4,2B (adaptador) | 262.144 | Hibrida Mamba2 + Transformer | Apache-2.0 | Hermano con adaptador LoRA sobre el mix completo, sin fusionar |

## Limitaciones y advertencias

- Modelo sin rechazo: la abliteration elimina el comportamiento de rechazo y no se anadio safety fine-tuning posterior; cumplira peticiones que Qwen3.5-4B rechaza, incluido contenido ilegal, sexual con menores, acoso dirigido o instrucciones de armas de destruccion masiva. La responsabilidad recae en el operador.
- Solo ingles: los datos de fine-tuning son exclusivamente en ingles y el comportamiento multilingue heredado no se ha probado tras el SFT.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el estilo de razonamiento destilado puede producir cadenas de pensamiento plausibles pero incorrectas.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al eliminar los rechazos, el modelo puede amplificar sesgos del corpus de destilacion sin filtro.
- Capacidad de vision no verificada: el pipeline declarado es image-text-to-text, pero la model card trunca la seccion de vision y no confirma que el fine-tuning preserve esa capacidad.
- Sin benchmarks: no hay metricas publicadas que permitan estimar el rendimiento real frente al base o a alternativas.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativa local; el autor desaconseja dominios de seguridad critica (medico, legal, financiero).
- Modelo de 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni soporte.
- No apto para servir a menores ni a terceros no autenticados sin una capa de seguridad externa.
- No se documenta soporte de tool calling; no asumir integracion agentica sin validacion previa.

## Enlaces

- [Hugging Face: ozaa77/Qwen-3.5-4B-Uncensored-HauhauCS-Distill-Fable-Astra](https://huggingface.co/ozaa77/Qwen-3.5-4B-Uncensored-HauhauCS-Distill-Fable-Astra)
- [Modelo base abliterado: DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark](https://huggingface.co/DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark)
- [Modelo original: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Dataset de entrenamiento: ozaa77/Cogito-0.9-qwen-sft-mix](https://huggingface.co/datasets/ozaa77/Cogito-0.9-qwen-sft-mix)
- [Dataset auxiliar: MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x](https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x)
- [Dataset auxiliar: guell00/Astra-COT-40K](https://huggingface.co/datasets/guell00/Astra-COT-40K)
- [Modelo hermano con adaptador: ozaa77/Cogito-0.9-qwen-sft-adapter](https://huggingface.co/ozaa77/Cogito-0.9-qwen-sft-adapter)
- [TRL](https://github.com/huggingface/trl)
- [Unsloth](https://github.com/unslothai/unsloth)
- [Paper de referencia citado en los tags: arXiv:1910.09700](https://arxiv.org/abs/1910.09700)
