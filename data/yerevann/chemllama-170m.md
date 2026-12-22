# yerevann/ChemLlama-170M

## Resumen

ChemLlama-170M es un modelo de lenguaje químico de tipo decoder-only desarrollado por YerevaNN (autores: Gor Simonyan, Artur Safrastyan, Tigran Fahradyan y Hrant Khachatrian), entrenado desde cero sobre cadenas SMILES. Forma parte de una familia de cuatro tamanos ChemLlama publicados junto al estudio *Downstream Transfer of Scaling in Molecular Language Models* (arXiv:2612.10613). No es un ajuste fino de pesos de Meta Llama: el checkpoint se preentreno integramente con la arquitectura Llama-3 y el tokenizador Llama-3.

Con 169.292.544 parametros (aproximadamente 170M), 8 capas, hidden size de 768 y una longitud de contexto de 2048 tokens, el modelo esta pensado para investigacion en modelos de lenguaje quimicos: modelado de lenguaje SMILES, generacion molecular condicionada por propiedades, ajuste fino para prediccion de propiedades y uso como modelo proponente en bucles de optimizacion molecular. Su relevancia actual radica en que permite estudiar como escala el rendimiento en tareas quimicas downstream con un presupuesto de entrenamiento controlado (unos 31,46B tokens) y una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-3 decoder-only causal, embeddings de entrada/salida atados, RoPE |
| Parametros totales | 169.292.544 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | no disponible (entrenado sobre SMILES, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles arquitectonicos adicionales de la model card: 8 capas, hidden size 768, 16 cabezas de atencion query y 8 key-value, FFN de 3072, vocabulario de 128.256 tokens (tokenizador Llama-3), precision FP32.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama-3 con embeddings de entrada y salida atados, embeddings posicionales rotatorios (RoPE) y el tokenizador Llama-3 de vocabulario 128.256. Es un transformer denso de 8 capas con 16 cabezas query y 8 key-value, hidden size 768 y FFN de 3072. El checkpoint se preentreno desde cero, no es un fine-tune de pesos de Meta Llama.

El preentrenamiento utilizo el corpus PubChemForLM publicado con Chemlactica: SMILES estandarizados con RDKit procedentes de PubChem, junto con descriptores calculados y pares de moleculas relacionadas. Se empleo un presupuesto de entrenamiento emparejado de aproximadamente 30 mil millones de tokens entre los cuatro tamanos de ChemLlama. Datos concretos del entrenamiento: learning rate pico de 6e-4, batch global de 768, 31,46B tokens, 20.000 pasos, longitud de secuencia 2048, optimizador AdamW en FP32 y perdida de validacion final de 0,397. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Modelado de lenguaje sobre cadenas SMILES (generacion autoregresiva de moleculas).
- Generacion molecular condicionada por propiedades (property-conditioned molecular generation).
- Base para ajuste fino en tareas de prediccion de propiedades moleculares.
- Uso como modelo proponente dentro de bucles de optimizacion molecular.
- Generacion de texto en el dominio quimico (no es un modelo de proposito general en lenguaje natural).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el entrenamiento se limita a SMILES.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Integracion con text-generation-inference y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Modelado de lenguaje SMILES para investigacion: generar y puntuar cadenas SMILES validas para estudiar la distribucion aprendida por el modelo sobre el espacio quimico de PubChem.
- Generacion molecular condicionada por propiedades: dada una propiedad objetivo (por ejemplo, un descriptor calculado), usar el modelo como generador autoregresivo de candidatos moleculares que despues se filtran con RDKit.
- Ajuste fino para prediccion de propiedades: partir del checkpoint preentrenado y hacer fine-tuning supervisado con etiquetas de propiedades para tareas de regresion o clasificacion molecular.
- Modelo proponente en optimizacion molecular: integrarlo en bucles de optimizacion (por ejemplo, basados en docking o funciones de score) donde el modelo propone nuevas moleculas en cada iteracion.
- Estudio de escalado: al compartir presupuesto de entrenamiento con los otros tres tamanos de ChemLlama, sirve para analizar la transferencia downstream del escalado en modelos de lenguaje moleculares.
- Filtrado y validacion previa en pipelines quimioinformaticos: generar candidatos y pasarlos por validacion quimica independiente (RDKit, reglas de validez) antes de cualquier evaluacion experimental.
- Reproducibilidad de investigacion: el codigo de evaluacion y optimizacion esta disponible en el repositorio MolScaling, lo que facilita replicar los experimentos del paper con este checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de validacion final del preentrenamiento (0,397) y remite al paper arXiv:2612.10613 para los resultados de docking y prediccion de propiedades, que dependen del protocolo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,68 GB solo para pesos (169,3M parametros x 4 bytes), mas overhead de activaciones y contexto; en la practica, unos 2-3 GB en FP32 con contexto completo de 2048 tokens.
- En cuantizacion de 16 bits (FP16/BF16) los pesos ocupan unos 0,34 GB; en 8 bits, unos 0,17 GB. Los tipos de cuantizacion concretos publicados no estan disponibles.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por capacidad de memoria (por ejemplo, RTX 3060, RTX 4090); para cargas de investigacion con lotes grandes, A100 o H100 aportan mayor throughput.
- Cabe holgadamente en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (metodo oficial de la model card), text-generation-inference (tag en el Hub) y endpoints compatibles; no se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChemLlama-170M | 169,3M | 2048 | SMILES / quimica | Apache 2.0 | Hugging Face (yerevann/ChemLlama-170M) |
| Otros tamanos de la familia ChemLlama | no disponible (cuatro tamanos en total) | no disponible | SMILES / quimica | Apache 2.0 (segun el paper) | no disponible |
| Chemlactica (referencia del corpus) | no disponible | no disponible | SMILES / quimica | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto y rendimiento frente a alternativas concretas de la misma categoria; la unica comparacion documentada es interna a la familia ChemLlama, que comparte presupuesto de entrenamiento entre sus cuatro tamanos.

## Limitaciones y advertencias

- El modelo se entreno sobre SMILES derivados de PubChem y puede copiar moleculas del conjunto de entrenamiento, especialmente ante prompts de propiedades escalares.
- El rendimiento en tareas downstream no siempre mejora con el tamano del modelo, segun advierte la propia model card.
- Los resultados de docking y prediccion de propiedades del paper dependen del protocolo de evaluacion, no solo de la perdida de preentrenamiento.
- Es un modelo de investigacion: las moleculas generadas y las predicciones de propiedades deben validarse con herramientas quimicas independientes antes de cualquier uso experimental.
- No es un modelo de proposito general: no hay informacion sobre capacidades en lenguaje natural, tool calling, agentes ni multilingue.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantias de idoneidad para produccion.
- No se han publicado benchmarks estandar en la informacion disponible, lo que dificulta la comparacion objetiva con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/yerevann/ChemLlama-170M
- Paper (arXiv): https://arxiv.org/abs/2612.10613
- Codigo (GitHub): https://github.com/YerevaNN/MolScaling
- Contacto del autor: gor@yerevann.com
