# sam-llm-dev/Llama-3.2-3B-SAM-GGUF

## Resumen

Llama-3.2-3B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sam-llm-dev. El objetivo declarado es ofrecer explicaciones educativas densas en hechos con una huella de VRAM reducida, de modo que pueda ejecutarse en hardware de consumo modesto y dispositivos edge. Se distribuye en formato GGUF, lo que facilita su despliegue con llama.cpp y derivados.

El modelo hereda la arquitectura y el tamano de 3B parametros del Llama 3.2 base, pero el autor no publica detalles sobre el numero exacto de parametros totales, la longitud de contexto efectiva tras el ajuste ni la composicion del dataset de entrenamiento (solo se referencia `sam-llm-dev/SAM-Family-Dataset`). La model card documenta tres versiones del ajuste (v1.1, v1.2, v1.3) con cambios en el dataset y en la tecnica de LoRA.

Es relevante ahora porque representa un ejemplo de ajuste fino ligero orientado a educacion y bajo consumo de recursos, con cuantizaciones Q4_K_M, Q8_0 y F16 publicadas. No obstante, los propios benchmarks del autor muestran un rendimiento matematico bajo, y el autor advierte explicitamente de que el modelo no debe usarse para matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 3B), ajuste fino con QLoRA |
| Parametros totales | no disponible (el modelo base es de 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q4_K_M |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | GGUF (tambien etiquetado como transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por QLoRA sobre `meta-llama/Llama-3.2-3B-Instruct`. La arquitectura subyacente es la de Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y RoPE, aunque la model card no detalla hiperparametros de atencion ni la ventana de contexto efectiva. El ajuste se realizo en precision reducida (8-bit LoRA en la version v1.3, segun el changelog), lo que explica el enfasis en el bajo consumo de VRAM.

El entrenamiento utilizo el dataset `sam-llm-dev/SAM-Family-Dataset`, del que no se publican ni el numero de tokens ni la composicion. El changelog indica que la v1.1 empleo un conjunto deduplicado, la v1.2 amplio el dataset a 4.500 lineas y la v1.3 uso un dataset mas diverso con LoRA de 8 bits. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La model card anuncia una hoja de ruta para la v2.0 con un pipeline RAG y una herramienta de calculo en Python.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicaciones educativas concisas y densas en hechos.
- Razonamiento basico y descomposicion de conceptos para estudiantes y docentes.
- Capacidad matematica limitada y explicitamente desaconsejada por el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Explicaciones educativas para estudiantes: el modelo esta ajustado para descomponer conceptos de forma clara y breve, lo que lo hace adecuado como asistente de estudio en ingles sobre hardware de consumo.
- Despliegue en dispositivos edge o portatiles con poca VRAM: la cuantizacion Q4_K_M reduce el requisito a unos 2,5-3,0 GB, permitiendo ejecucion local en equipos modestos.
- Prototipado rapido de asistentes conversacionales: al estar en GGUF, puede integrarse en llama.cpp u Ollama para pruebas de concepto sin infraestructura GPU dedicada.
- Generacion de material de repaso o resumenes: el enfoque en explicaciones densas en hechos lo hace util para producir notas de estudio en ingles.
- Educacion asistida en entornos con recursos limitados: su bajo consumo permite desplegarlo en aulas o laboratorios con GPU de gama baja.
- Base para experimentos de ajuste fino adicional: al ser un derivado LoRA documentado, sirve como punto de partida para investigaciones sobre QLoRA en modelos pequenos.
- No se recomienda su uso en tareas matematicas ni en escenarios que requieran verificacion factual estricta, segun las advertencias del autor.

## Benchmarks y rendimiento

La model card publica una evaluacion propia sobre 20 preguntas, comparando variantes de cuantizacion con y sin interprete de Python:

| Variante | Sin Python (estandar) | Con Python (interprete de codigo) |
|---|---|---|
| Llama-3.2-3B-SAM-v1.0-Q4_K_M.gguf | 50,0 % (10/20) | 45,0 % (9/20) |
| Llama-3.2-3B-SAM-v1.0-F16.gguf | 55,0 % (11/20) | 40,0 % (8/20) |
| Llama-3.2-3B-SAM-v1.0-Q8_0.gguf | 25,0 % (5/20) | 35,0 % (7/20) |

El autor reconoce que estos resultados no son optimos y advierte de que el modelo no debe usarse para matematicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM aproximada segun la model card:
  - FP16: ~7,0-7,5 GB.
  - Q8_0: ~4,0-4,5 GB.
  - Q4_K_M: ~2,5-3,0 GB.
- GPU recomendadas: no disponible de forma explicita; por el perfil de VRAM, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores, y en GPUs profesionales como A100 o H100 con holgura.
- Cabe en GPU de consumo: si, especialmente en cuantizacion Q4_K_M (2,5-3,0 GB) y Q8_0 (4,0-4,5 GB).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; tambien transformers segun la libreria declarada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-SAM (este) | 3B (base) | no disponible | Llama 3.2 Community | GGUF | Ajuste QLoRA educativo, solo ingles |
| Llama-3.2-3B-Instruct | 3B | 128K (segun Meta) | Llama 3.2 Community | safetensors, GGUF | Modelo base oficial, multilingue |
| Qwen2.5-3B-Instruct | 3B | 32K (segun Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa abierta multilingue |
| Phi-3.5-mini-instruct | 3,8B | 128K (segun Microsoft) | MIT | safetensors, GGUF | Enfoque en razonamiento y codigo |

La comparativa se basa en datos publicos de los modelos alternativos; el modelo SAM no publica contexto ni parametros exactos tras el ajuste.

## Limitaciones y advertencias

- Rendimiento matematico bajo y explicitamente desaconsejado por el autor.
- Evaluacion muy limitada (20 preguntas) y sin benchmarks estandar, por lo que la calidad general no esta verificada.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion en contenidos factuales; el autor planea mitigarlo con RAG en la v2.0.
- Licencia Llama 3.2 Community: restricciones de uso comercial y obligaciones de atribucion segun el acuerdo de licencia y la politica de uso aceptable de Meta.
- No se documenta soporte de tool calling, agentes ni contexto extendido.
- El tamano del repositorio (25,8 GB) incluye multiples cuantizaciones; no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-3B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Contacto del autor: samllmdev@gmail.com
