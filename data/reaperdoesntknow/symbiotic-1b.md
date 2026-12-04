# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B es un modelo de generacion de texto publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. Se presenta como un fine-tune del modelo base Qwen/Qwen3-0.6B (596.049.920 parametros reales segun los pesos en safetensors), aunque la model card lo denomina "SymbioticLM-1B" y lo describe como una arquitectura hibrida simbolico-transformer con memoria episodica persistente. El modelo se entrena sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268 y esta orientado a razonamiento simbolico, matematicas y generacion de explicaciones tipo grafo.

La propuesta tecnica del autor anade, sobre el backbone transformer rotatorio de Qwen3-0.6B, una serie de modulos simbolicos propietarios (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) y una memoria de 2048 vectores simbolicos, todo ello enmarcado en el marco teorico "Discrepancy Calculus". Es relevante ahora porque propone inferencia en CPU y entornos embebidos con un modelo por debajo de los 600 millones de parametros, un nicho poco cubierto por los modelos generalistas actuales.

Conviene advertir que la model card contiene afirmaciones no verificables de forma independiente (modulos simbolicos, "dream mode", memoria persistente) y que el numero de descargas (2377) y likes (5) sugiere un uso mayoritariamente exploratorio. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer rotatorio (Qwen3) con pipeline simbolico anadido (hibrido simbolico-transformer, segun el autor) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y model.bin; no hay GGUF en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | afl-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, model.bin (PyTorch), memory.pt (memoria simbolica serializada) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only con atencion rotatoria (RoPE) de aproximadamente 596 millones de parametros. Sobre esa base, el autor declara haber anadido un pipeline de procesamiento simbolico con dimension simbolica de 1024 y cuatro modulos: ThoughtDynamicsLNN (red neuronal liquida para dinamica de pensamiento), CrystallineProcessor (GNN de convolucion DNAConv), LiquidThoughtProcessor y HelicalDNAProcessor. Ademas, incorpora una memoria episodica de 2048 vectores simbolicos con recuperacion entropica y contextual, serializada en memory.pt, y un "dream mode" de simulacion simbolica mediante ThoughtGenerator.

El entrenamiento se realiza sobre 0xZee/dataset-CoT-Advanced-Calculus-268, un dataset de cadenas de razonamiento (CoT) de calculo avanzado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, ni si hubo fases de RLHF o DPO. El tokenizer incluye tokens simbolicos personalizados (<THM>, <LEM>, <D_IF>) mapeados a logica, lo que sugiere un preprocesado orientado a notacion matematica formal. No hay informacion verificable sobre innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento matematico y calculo avanzado.
- Razonamiento simbolico y generacion de explicaciones tipo grafo (segun el autor).
- Generacion de cadenas de razonamiento (CoT) para problemas de calculo, derivadas e integrales.
- Generacion de codigo de pequeno tamano y modelado matematico procedimental.
- Memoria episodica persistente de 2048 vectores simbolicos con recuperacion contextual.
- Soporte de tokens especiales para teoremas, lemas y definiciones (<THM>, <LEM>, <D_IF>).
- Inferencia optimizada para CPU y entornos embebidos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas al ingles.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Tutoria educativa de calculo: el modelo puede generar cadenas de razonamiento paso a paso sobre derivadas e integrales, apoyandose en su entrenamiento especifico en CoT de calculo avanzado y en los tokens de lema y teorema.
- Asistente de investigacion en entornos con recursos limitados: al caber en CPU, puede desplegarse en portatiles o servidores sin GPU para tareas de exploracion simbolica y borradores de demostraciones.
- Generacion de explicaciones tipo grafo: util para producir explicaciones estructuradas de conceptos matematicos en herramientas educativas o documentacion tecnica.
- Prototipado de agentes con memoria: la memoria episodica de 2048 vectores permite construir asistentes conversacionales que recuerden contexto entre sesiones en aplicaciones de laboratorio.
- Generacion de codigo matematico de pequeno tamano: adecuado para producir snippets de Python o pseudocodigo en pipelines de calculo simbolico (SymPy, NumPy) en entornos de CI con CPU.
- Experimentacion en investigacion sobre arquitecturas hibridas: sirve como banco de pruebas para estudiar la integracion de modulos simbolicos sobre un backbone transformer pequeno.
- Despliegue embebido en dispositivos edge: su tamano inferior a 600 millones de parametros permite inferencia en Raspberry Pi o dispositivos similares con cuantizacion (aunque no se publican pesos GGUF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,2 GB solo para pesos (596 M parametros x 2 bytes), mas overhead de activaciones y memoria simbolica.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,6 GB; en 4 bits, aproximadamente 0,3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) es suficiente; tambien A100/H100 para despliegues por lotes, aunque el modelo esta pensado para CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), endpoints compatibles; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput estimados: no disponible. Al ser un modelo de 0,6 B, la inferencia en CPU deberia ser interactiva, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-1B | 596 M | no disponible | afl-3.0 | Hugging Face | Fine-tune de Qwen3-0.6B con modulos simbolicos |
| Qwen/Qwen3-0.6B | 596 M | 32 K (segun model card original de Qwen) | Apache 2.0 | Hugging Face | Modelo base, mas permisivo y con contexto documentado |
| Qwen3-1.7B | 1,7 B | 32 K | Apache 2.0 | Hugging Face | Version superior del mismo linaje, mayor calidad general |
| SmolLM2-360M | 360 M | 8 K | Apache 2.0 | Hugging Face | Alternativa pequena para CPU, sin modulos simbolicos |

La comparativa se limita a parametros, contexto y licencia porque no hay benchmarks publicados de Symbiotic-1B. El modelo base Qwen3-0.6B ofrece una licencia mas permisiva (Apache 2.0 frente a AFL-3.0) y un contexto documentado, lo que en produccion suele ser preferible salvo que se necesiten especificamente las capacidades simbolicas declaradas.

## Limitaciones y advertencias

- Menor fluidez en lenguaje libre que variantes mayores, segun reconoce el propio autor.
- La precision simbolica depende de la curacion de la memoria; sin ella, el rendimiento puede degradarse.
- El "dream mode" requiere calentamiento o sembrado simbolico para consultas complejas.
- Riesgo de alucinacion en razonamiento matematico no verificado; no hay benchmarks que respalden las capacidades declaradas.
- Idioma limitado al ingles; no se garantiza calidad en castellano.
- Licencia AFL-3.0: permite uso comercial pero impone obligaciones de atribucion y copyleft limitado; conviene revisar los terminos antes de integrarlo en producto.
- Las afirmaciones sobre modulos simbolicos, memoria persistente y "Discrepancy Calculus" no han sido validadas de forma independiente y deben tratarse con cautela.
- No se publican pesos cuantizados (GGUF), lo que complica el despliegue en llama.cpp u Ollama sin conversion manual.
- El numero de descargas y likes es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-8B, https://huggingface.co/reaperdoesntknow/Symiotic-14B, https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
