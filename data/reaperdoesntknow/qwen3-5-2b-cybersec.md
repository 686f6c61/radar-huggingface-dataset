# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un ajuste fino (fine-tune) del checkpoint Qwen3.5 2B de Unsloth, publicado por el usuario reaperdoesntknow y orientado a dominios de ciberseguridad. El modelo parte de la arquitectura Qwen3.5 en su variante de 2B parametros y ha sido entrenado sobre el dataset Trendyol Cybersecurity Instruction Tuning Dataset, segun los metadatos del repositorio. Se distribuye en formato Transformers/Safetensors y conserva la licencia Apache-2.0 del modelo base.

El modelo esta pensado para investigacion y experimentacion local: la propia model card indica que no se han publicado resultados de benchmarks, comparativas con el modelo base ni evaluaciones de seguridad. Por tanto, no debe considerarse una autoridad validada en ciberseguridad. Su interes practico reside en ser un checkpoint pequeno (2.274 millones de parametros) que cabe en hardware de consumo y permite prototipar rapidamente respuestas a instrucciones tecnicas de seguridad.

La relevancia actual es la de un modelo de nicho dentro de una coleccion mas amplia (CIx cybersecurity models) del mismo autor, util para comparar comportamiento frente al Qwen3.5 2B original y para experimentos de cuantizacion, ya que existe una build GGUF separada. La informacion disponible sobre entrenamiento, datos y evaluacion es escasa y debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 conditional-generation (transformer multimodal texto+vision) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo principal; existe build GGUF en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 en configuracion de generacion condicional, con componentes de texto y vision segun la configuracion del repositorio. El checkpoint inmediato es unsloth/Qwen3.5-2B, y el fine-tune se asocia al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, tecnicas de alineacion (RLHF/DPO) ni criterios de seleccion de checkpoint.

La model card reconoce explicitamente que no se publican detalles de preprocesamiento, comprobaciones de contaminacion ni evaluaciones de seguridad. El unico dato tecnico verificable es el tamano de parametros (2.274 millones) y el formato de exportacion a Safetensors, compatible con versiones recientes de Transformers que soporten esta arquitectura.

## Capacidades

- Generacion de texto conversacional en ingles, con foco en instrucciones tecnicas de ciberseguridad.
- Razonamiento sobre conceptos de seguridad (principio de minimo privilegio, controles de acceso, etc.) segun los ejemplos de la model card.
- Componente de vision declarado en la configuracion (image-text-to-text), aunque no se detalla su alcance ni calidad.
- Soporte de plantilla de chat mediante `apply_chat_template` en Transformers.
- Capacidad multilingue limitada: solo se declara ingles.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico.

## Casos de uso

- Prototipado local de asistentes de ciberseguridad: el modelo cabe en hardware de consumo y permite iterar rapidamente sobre respuestas a preguntas tecnicas de seguridad en un entorno aislado.
- Comparacion con el modelo base: util para investigar como un fine-tune de 2B cambia el comportamiento frente a unsloth/Qwen3.5-2B en prompts de seguridad.
- Generacion de material formativo: redaccion de explicaciones introductorias sobre conceptos como minimo privilegio o segmentacion de red, siempre con revision humana.
- Experimentos de cuantizacion: al existir una build GGUF separada, sirve para medir degradacion de calidad tras cuantizar un modelo de nicho.
- Analisis de textos de seguridad: resumen o reformulacion de politicas y guias tecnicas en ingles, con validacion posterior.
- Investigacion academica sobre sesgos y alucinacion: el modelo es un caso de estudio de fine-tune pequeno sin evaluacion publicada, util para estudiar riesgos en dominios de doble uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no existe informe versionado de evaluacion, comparativa con baseline ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 4,5 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2,5-3 GB; en 4 bits: en torno a 1,5-2 GB (estimaciones teoricas, no verificadas en la informacion disponible).
- GPU recomendadas: cualquier GPU con 6-8 GB o mas para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues mayores.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas en cuantizacion, aunque el dato exacto no esta publicado.
- Opciones de despliegue: Transformers (segun la model card), llama.cpp/Ollama mediante la build GGUF del repositorio separado; vLLM y TGI no confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B-CyberSec | 2.274 M | no disponible | Apache-2.0 | Hugging Face (2261 descargas) |
| unsloth/Qwen3.5-2B (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ciberseguridad de 2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar; la unica comparacion posible es de linaje (el modelo base de Unsloth) y de licencia.

## Limitaciones y advertencias

- Puede generar guia tecnica incorrecta o insegura; no debe ejecutarse ningun comando generado sin revision y aislamiento.
- El dataset de entrenamiento puede contener errores, practicas obsoletas o material sensible de doble uso.
- No se documentan preprocesamiento, comprobaciones de contaminacion ni hiperparametros, lo que impide reproducir el entrenamiento.
- No hay evaluacion de alucinacion, salida danina ni uso indebido publicada.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- No debe usarse como base unica para respuesta a incidentes, divulgacion de vulnerabilidades o decisiones de control de acceso.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluacion hace arriesgado desplegarlo en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Build GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Modelo base inmediato: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
