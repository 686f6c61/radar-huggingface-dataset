# OhRats/Qwen4-35B-A3B-Water

## Resumen

OhRats/Qwen4-35B-A3B-Water es un conjunto de cuantizaciones experimentales del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario OhRats el 21 de diciembre de 2026. Utiliza un formato propietario denominado "Water" con una variante de cuantizacion llamada Trellis2D, disenada por OhRats Technologies. El objetivo declarado es reducir el peso del tronco de texto BF16 de 65,3 GiB a entre 8,2 GB y 18,2 GB manteniendo una calidad medible en tareas de prediccion de siguiente token.

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun el nombre del checkpoint. La cuantizacion aplica 4,0 bits por peso (bpw) a las proyecciones densas y entre 1,5 y 4,0 bpw a los expertos enrutados del MoE, con realimentacion de error a nivel de par generada a partir de activaciones sinteticas. La tabla de n-gramas PLE dispersa no se incluye en el checkpoint y se carga bajo demanda desde el modelo base.

La relevancia de esta ficha es limitada pero tecnica: el modelo solo puede cargarse con el runtime Water, la licencia declarada es Apache 2.0 y no hay informacion sobre idiomas, arquitectura exacta ni benchmarks estandar. Se trata de un artefacto de investigacion con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nombre del modelo base; detalles no disponibles) |
| Parametros totales | 35.000 millones (segun nombre; no confirmado en model card) |
| Parametros activos | 3.000 millones (segun nombre; no confirmado en model card) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun la columna "VRAM @ 1M" |
| Tipos de cuantizacion | Trellis2D: `m1.5d4.0`, `m2.0d4.0`, `m3.0d4.0`, `m4.0d4.0` (4,0 bpw denso; 1,5-4,0 bpw expertos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Water (propietario, requiere runtime Water); tamano del repo: 98,6 GB |

## Arquitectura y entrenamiento

La model card indica que el modelo base Qwen/Qwen4-35B-A3B tiene un tronco de texto BF16 de 65,3 GiB y una tabla de n-gramas PLE dispersa que se carga bajo demanda desde el propio modelo base. No se proporcionan detalles sobre la arquitectura interna (tipo de atencion, numero de capas, dimensiones, cabezas) ni sobre el entrenamiento del modelo base: composicion del dataset, numero de tokens, uso de RLHF o DPO, o algoritmos de entrenamiento.

La innovacion tecnica del checkpoint es el esquema de cuantizacion Trellis2D, que combina 4,0 bpw en proyecciones densas con 1,5 a 4,0 bpw en los expertos enrutados, y utiliza realimentacion de error a nivel de par obtenida de activaciones sinteticas. Se ofrecen cuatro modos de cuantizacion con calidad y tamano crecientes, evaluados sobre 12 ventanas de WikiText-2 de 2.048 tokens (12.276 predicciones). El modo 4 se etiqueta como "fast decode".

## Capacidades

- Generacion de texto autoregresiva en el modelo base (capacidades concretas no documentadas en la model card).
- Soporte MoE con enrutamiento disperso de expertos.
- Posible capacidad de contexto largo (hasta 1M tokens segun la medicion de VRAM).
- Tool calling, function calling, razonamiento multi-paso y agentes: no documentados.
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio o modo thinking: no documentadas.

## Casos de uso

- Investigacion sobre cuantizacion de MoE: el checkpoint sirve para validar el esquema Trellis2D comparando las cuatro variantes (m1.5, m2.0, m3.0, m4.0) contra el modelo base BF16 en tareas de siguiente token.
- Evaluacion de formatos propietarios: permite medir el coste de usar un runtime no estandar (Water) frente a GGUF, safetensors o vLLM en una GPU de consumo.
- Pruebas de inferencia en RTX 3090: el autor reporta entre 47 y 49 tok/s, por lo que es util para prototipar despliegues locales de 35B MoE en 24 GB de VRAM con contexto de hasta 1M.
- Estudio de calidad-peso: las cuatro variantes cubren de 8,2 GB a 18,2 GB y de 71,4 % a 87,9 % de Top-1 en WikiText-2, lo que permite trazar la curva de degradacion.
- Comparacion de decodificacion especulativa: el modo 4 ("fast decode") puede usarse para medir el efecto del nivel de cuantizacion en la velocidad de decodificacion.
- Experimentos de contexto largo: la medicion de VRAM a 1M tokens (13,7 a 22,3 GiB) es un punto de partida para evaluar cargas de atencion en contextos extensos.

## Benchmarks y rendimiento

Unica metrica publicada: prediccion de siguiente token en 12 ventanas de WikiText-2 de 2.048 tokens (12.276 predicciones) y throughput en RTX 3090.

| Variante | Tamano | VRAM @ 1M (K4V2) | Top-1 | KL | RTX 3090 |
|---|---:|---:|---:|---:|---:|
| `m1.5d4.0` | 8,2 GB | 13,7 GiB | 71,4 % | 0,530 | 49 tok/s |
| `m2.0d4.0` | 10,2 GB | 15,6 GiB | 79,1 % | 0,269 | 48 tok/s |
| `m3.0d4.0` | 14,2 GB | 19,3 GiB | 85,4 % | 0,115 | 49 tok/s |
| `m4.0d4.0` | 18,2 GB | 22,3 GiB | 87,9 % | 0,075 | 47 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia a contexto de 1M tokens: entre 13,7 GiB (`m1.5d4.0`) y 22,3 GiB (`m4.0d4.0`).
- GPU recomendadas: el autor solo reporta mediciones en RTX 3090 (24 GB). No hay datos para A100, H100 ni otros modelos.
- Cabe en GPU de consumo: sí, en RTX 3090 para las cuatro variantes a 1M de contexto; en tarjetas de 16 GB solo la variante `m1.5d4.0` (13,7 GiB) dejaria margen escaso.
- Opciones de despliegue: exclusivamente el runtime Water (`water start qwen4-35b-a3b:m3.0d4.0`), instalado mediante `curl -fsSL https://water.ohrats.party/install.sh | sh`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Renderimiento estimado: 47-49 tok/s en RTX 3090; la latencia no se publica.
- La tabla PLE dispersa de n-gramas se carga bajo demanda desde el modelo base, por lo que el despliegue requiere acceso al checkpoint original Qwen/Qwen4-35B-A3B (65,3 GiB BF16) ademas del repo cuantizado (98,6 GB).

## Comparativa con modelos similares

no disponible. No se han encontrado modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: los pesos no son cargables con las herramientas estandar del ecosistema (llama.cpp, vLLM, transformers) y requieren el runtime Water, cuya madurez y soporte a largo plazo no estan documentados.
- Dependencia del modelo base: la tabla PLE dispersa se carga bajo demanda desde Qwen/Qwen4-35B-A3B, por lo que el checkpoint por sí solo no es autosuficiente.
- Evaluacion muy limitada: solo 12.276 predicciones de WikiText-2; no hay benchmarks de razonamiento, codigo, matematicas ni multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el del modelo base.
- Idiomas: no documentados.
- Licencia Apache 2.0 declarada, pero no se especifica si las restricciones del runtime Water afectan al uso comercial; verificar terminos del repositorio y del runtime antes de produccion.
- Popularidad nula: 0 descargas y 1 like en el momento de la consulta; proyecto sin comunidad ni soporte conocido.
- El resultado de busqueda web disponible corresponde a un grabador de pantalla (screenrec.com) y no guarda relacion con el modelo; se descarta.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/Qwen4-35B-A3B-Water
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Water (GitHub): https://github.com/OhRats-Technologies/water
- Instalador Water: https://water.ohrats.party/install.sh
