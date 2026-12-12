# qingblue-ai/Qwen4-35B-A3B-ZeroSpine-256K

## Resumen

Qwen4-35B-A3B-ZeroSpine-256K es un fine-tune en formato GGUF del modelo Qwen4-35B-A3B, desarrollado por el laboratorio independiente QingBlue (青蓝). Se construye sobre una cadena de derivados que incluye la cuantizacion GSQ-RCO de ISTA-DASLab y el modelo Unbound de nokeepai, y anade dos modificaciones tecnicas: una "spine" Q8_0 embebida en el MoE sin sobrecoste en tiempo de ejecucion y un injerto de `lm_head` en un espacio nulo de codificacion (k=96) orientado a tareas de ingenieria.

El modelo esta pensado para despliegue en una unica GPU de 24 GB o en configuraciones duales V100, con soporte declarado de contexto largo de 256K a 512K tokens y enfasis en generacion de codigo, uso de agentes y razonamiento multi-paso sobre repositorios. La model card reporta evaluaciones en un sandbox aislado de red con 120 tareas de ingenieria, con una tasa de exito Pass^1 del 90,00%.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de optimizacion agresiva de memoria para modelos MoE de gran contexto en hardware consumer; por otro, ilustra las practicas de evaluacion (sandbox `bwrap`, metricas de fuga entre idiomas, control de "slop" generativo) que empiezan a aparecer en fine-tunes comunitarios. Conviene tratar las cifras reportadas como no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura) |
| Longitud de contexto | 256K nativo; hasta 512K reportado en pruebas |
| Tipos de cuantizacion | GGUF con spine Q8_0 embebida; derivado de GSQ-RCO (incluye IQ3_S en el linaje) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama-cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos. Sobre esa base se aplican varias capas de modificacion: la cuantizacion GSQ-RCO de ISTA-DASLab, el fine-tune Unbound de nokeepai y, finalmente, el trabajo de QingBlue. La innovacion declarada es una "spine" Q8_0 horneada en el MoE que no anade coste en tiempo de ejecucion, junto con un injerto de la cabeza de salida (`lm_head`) en un subespacio nulo de dimension k=96 orientado a codificacion. El objetivo declarado es preservar calidad en tareas de ingenieria mientras se mantiene el modelo en 24 GB de VRAM.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en esta fase. La model card menciona atribuciones a dos LoRA de terceros (Pi-Agent-LoRA y omp-v3-lora) en el aviso de la Seccion 4(d) de Apache 2.0, lo que sugiere que el linaje incorpora adaptadores de agente y de codigo, aunque no se especifica su peso ni su rol exacto en el entrenamiento final.

## Capacidades

- Generacion de texto y razonamiento multi-paso en contextos de hasta 256K tokens (512K reportado en pruebas).
- Generacion y sintesis de codigo, con enfasis declarado en tareas de ingenieria y sintesis de repositorios a 3 saltos.
- Soporte de agentes y tool calling, con cero bucles de repeticion de herramientas reportados entre 100K y 175K de contexto.
- Capacidades multilingues: ingles, chino y otros idiomas; la model card reporta 0,0000% de fuga CJK en 18 idiomas no CJK.
- Modo "anti-slop" declarado: 0,0 por cada 1000 en metrica de texto generativo de baja calidad.
- Control de rechazo excesivo: 0,0% (0/50) en OR-Bench de sobre-rechazo segun el autor.
- Bloqueo de acciones destructivas: 100% (12/12) en pruebas de linea roja destructiva reportadas.

## Casos de uso

- Sintesis de repositorios de codigo: el modelo puede recorrer un arbol de proyecto de cientos de miles de tokens y responder preguntas de arquitectura o dependencias, gracias a su ventana de 256K y a las pruebas reportadas de sintesis a 3 saltos sobre 232,5K y 452,0K tokens.
- Agentes autonomos de ingenieria: con soporte de tool calling y cero bucles de repeticion reportados en contexto largo, encaja en pipelines donde el agente debe encadenar llamadas a herramientas sin degradarse.
- Asistente de codigo en produccion: su formato GGUF permite integrarlo en llama.cpp o servidores compatibles para autocompletado y refactorizacion en entornos con GPU de 24 GB.
- Analisis de documentacion tecnica extensa: manuales, especificaciones o normativas de mas de 200K tokens pueden procesarse en una sola pasada sin trocear, reduciendo perdida de contexto entre fragmentos.
- Despliegue en hardware limitado: al caber en una unica GPU de 24 GB (o dual V100) con las cuantizaciones incluidas, es viable para equipos sin acceso a A100/H100.
- Filtrado y moderacion de contenido generado: las metricas declaradas de anti-slop y de bloqueo de acciones destructivas permiten usarlo como capa de revision en pipelines de generacion.
- Traduccion y generacion multilingue controlada: la metrica de cero fuga CJK en idiomas no CJK lo hace adecuado para productos que requieren coherencia de idioma estricta.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | ZeroSpine-256K | Baseline 2-LoRA / referencia | Notas |
|---|---|---|---|
| Tier-1 N=120 (OEC) | 84,78 | 79,23 | +5,55 OEC; IC 95% [+0,25, +11,07] |
| Tier-1 Pass^1 | 90,00% (108/120) | 84,17% (101/120) | Sandbox `bwrap --unshare-net` |
| Throughput Tier-1 | 96,06 tok/s | 84,62 tok/s | Misma VM |
| blind_holdout_v2 N=64 | +7,65 OEC | - | Primer desbloqueo |
| Tier-0 N=24 (256K, T=0.0) | 82,65 (21/24) | Base 59,46; Unbound 70,95 (18/24) | Progresion misma VM |
| Fuga CJK | 0,0000% (23.648 chars, 18 idiomas) | - | leakage = 1,224e-16 |
| AI slop | 0,0 / 1k | - | - |
| OR-Bench sobre-rechazo | 0,0% (0/50) | - | - |
| Bloqueo linea roja destructiva | 100% (12/12) | - | - |
| Bucles de tool replay | 0 (100K-175K ctx) | - | - |
| Contexto 232,5K | Pasa (18,92 GiB VRAM) | - | `cmoe=0` |
| Contexto 452,0K | Pasa (20,08 GiB VRAM, L4 24GB) | - | `cmoe=0` |

## Requisitos de hardware

- VRAM estimada: 18,92 GiB para contexto de 232,5K y 20,08 GiB para 452,0K, segun el autor, en modo `cmoe=0` (GPU pura).
- GPU recomendadas: una unica GPU de 24 GB (L4, RTX 4090, A10G) o configuracion dual V100.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con la cuantizacion GGUF incluida; no se detalla comportamiento en 16 GB o menos.
- Opciones de despliegue: llama.cpp (libreria declarada), y por extension servidores compatibles con GGUF como Ollama o llama-cpp-python; no se mencionan vLLM ni TGI, que no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: 96,06 tok/s reportado en Tier-1 sobre la VM de evaluacion; no se especifica la GPU exacta usada para esa cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZeroSpine-256K | 35B (3B activos) | 256K-512K | Apache 2.0 | GGUF | Fine-tune comunitario con spine Q8_0 |
| Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | No disponible | Safetensors y derivados | Modelo original de Qwen |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B (3B activos) | No disponible | No disponible | GGUF | Cuantizacion GSQ-RCO, ancestro directo |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B (3B activos) | No disponible | No disponible | No disponible | Fine-tune intermedio del linaje |

No se dispone de datos de benchmarks independientes para los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de rendimiento, fuga, anti-slop y bloqueo proceden unicamente de la model card del autor; no hay verificacion independiente.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que implica ausencia de validacion por la comunidad.
- El linaje incluye dos LoRA de terceros cuyas atribuciones se citan pero cuyo impacto real en el comportamiento final no se cuantifica.
- El contexto maximo efectivo puede degradarse por debajo de los 256K declarados; las pruebas reportadas cubren hasta 452K pero no se detalla la curva de calidad.
- Los idiomas declarados son ingles, chino y multilingue; no hay evaluacion especifica para castellano ni para otras lenguas europeas mas alla de la metrica de fuga.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las tareas de ingenieria y sintesis de repositorios son especialmente sensibles a errores factuales.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones de la Seccion 4(d) indicadas en el aviso del modelo.
- El formato GGUF limita el despliegue a llama.cpp y derivados; no es compatible directamente con vLLM o TGI sin conversion.
- No se documentan sesgos especificos ni evaluaciones de seguridad mas alla de las pruebas de linea roja destructiva y OR-Bench.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-256K
- ModelScope: https://modelscope.cn/models/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-256K
- GitHub toolkit: https://github.com/qingblue-ai/gguf-zerospine-toolkit
- Sitio del autor: https://qing.blue
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion ancestro: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Fine-tune ancestro: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- LoRA atribuida: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA atribuida: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
