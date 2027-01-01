# tvergho/qwen3-1.7b-taigi-translator-4bit

## Resumen

Qwen3-1.7B Taigi ↔ English Translator es un ajuste fino del modelo Qwen/Qwen3-1.7B (1.700 millones de parametros) publicado por el usuario tvergho en Hugging Face. La ficha lo distribuye en formato MLX cuantizado a 4 bits, una variante pensada para ejecucion local en hardware de Apple. El proposito declarado es la traduccion bidireccional entre taiwanes hokkien (taigi, escrito con caracteres chinos MOE del Ministerio de Educacion de Taiwan) o chino tradicional, y ingles conversacional.

El modelo se ha obtienido mediante ajuste fino con LoRA (version v3) sobre el modelo base Qwen3, usando turnos multioracion con formato compatible con Breeze-ASR, derivados del conjunto de datos `sarahwei/Taiwanese-Minnan-Example-Sentences` (CC BY-NC-SA 4.0). La licencia final es CC BY-NC-SA 4.0, por lo que el uso comercial queda restringido a la autorizacion del autor original de los datos y del modelo.

Es relevante porque cubre un par de idiomas de bajos recursos (taigi) que normalmente no esta soportado por los modeles generalistas, y lo hace con un tamano que permite ejecucion en edge (1.7B, 4 bits). El autor indica que esta destinado a traduccion personal y no comercial sin conexion en la aplicacion iOS TaigiLive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; ajuste fino con LoRA v3) |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | ingles (etiqueta de la model card); tareas de traduccion taigi / chino tradicional ↔ ingles |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer Qwen/Qwen3-1.7B (Apache 2.0) mediante LoRA en su version v3. El ajuste se realizo sobre turnos multioracion con formato compatible con Breeze-ASR, generados a partir del conjunto `sarahwei/Taiwanese-Minnan-Example-Sentences` (CC BY-NC-SA 4.0). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable es practica: empaquetar un traductor taigi-ingles en un modelo de 1.7B cuantizado a 4 bits con el formato MLX, orientado a ejecucion local en dispositivos Apple (edge). No se mencionan tecnicas como decodificacion especulativa ni attention linear.

## Capacidades

- Traduccion bidireccional entre taiwanes hokkien (taigi, escritura MOE) o chino tradicional y ingles conversacional.
- Procesamiento de entradas multioracion y de turnos con formato compatible con Breeze-ASR.
- Ejecucion local en hardware Apple mediante MLX.
- Capacidades multilingues limitadas al par informado (taigi / chino tradicional ↔ ingles); no se documentan otras.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio o modo de razonamiento en la informacion disponible.

## Casos de uso

- Traduccion personal sin conexion en iOS: integrado en la aplicacion TaigiLive para traducir conversaciones taigi ↔ ingles en el dispositivo, sin depender de API externas, gracias al tamano de 1.7B y cuantizacion a 4 bits.
- Subtitulado o transcripcion asistida: al aceptar turnos con formato Breeze-ASR, se puede encadenar con un sistema ASR que transcriba taigi y traducir la salida al ingles para revision humana.
- Herramientas educativas de aprendizaje de taigi: traduccion de frases de ejemplo del dataset para generar ejercicios o glosarios taigi-ingles en aplicaciones de estudio.
- Prototipado de asistentes conversacionales en comunidades de habla hokkien: permite construir demos locales de chat bilingue en entornos con conectividad limitada.
- Procesamiento de archivos y notas en chino tradicional: traduccion de notas o documentos cortos a ingles conversacional para su posterior analisis.
- Investigacion sobre modelos de bajos recursos: base para experimentos de ajuste fino adicional o evaluacion de traduccion automatica en taigi, gracias a su licencia abierta y tamano pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,9 GB en formato 4 bits MLX; se requiere aproximadamente esa cantidad de memoria unificada para cargar los pesos, mas margen para el contexto.
- GPU recomendadas: no disponible; el modelo usa el framework MLX, disenado para chips Apple (serie M).
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (orientativamente 4 GB o mas, no confirmado en la model card).
- Opciones de despliegue: MLX (libreria indicada en la model card). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tvergho/qwen3-1.7b-taigi-translator-4bit | 1,7B | no disponible | sin benchmarks publicados | CC BY-NC-SA 4.0 | Hugging Face (MLX, 4 bits) |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | no disponible | sin datos en la ficha | Apache 2.0 | Hugging Face |
| Alternativas especificas de traduccion taigi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables especificos para traduccion taigi-ingles.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; cualquier obra derivada debe compartirse con la misma licencia.
- El modelo esta destinado exclusivamente a traduccion personal y no comercial sin conexion segun el autor.
- Riesgo de alucinacion en traduccion de idiomas de bajos recursos: el tamano de 1.7B y el dataset limitado pueden producir traducciones imprecisas, especialmente fuera del dominio conversacional del entrenamiento.
- Cobertura limitada a taigi (escritura MOE) y chino tradicional hacia ingles; no se documentan otros pares de idiomas.
- El entrenamiento se realizo con LoRA v3 y datos de un unico dataset, por lo que puede presentar sesgos de dominio y estilo del corpus original.
- No se documentan contexto maximo ni requisitos exactos de memoria; el despliegue fuera de MLX no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tvergho/qwen3-1.7b-taigi-translator-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/sarahwei/Taiwanese-Minnan-Example-Sentences
