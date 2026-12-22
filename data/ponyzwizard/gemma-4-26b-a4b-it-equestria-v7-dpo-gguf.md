# ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF

## Resumen

`gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF` es una cuantizacion GGUF de un ajuste fino del modelo `google/gemma-4-26B-A4B-it`, publicado por el usuario `ponyzwizard`. El modelo esta especializado en dialogo de personajes en tiempo real, conversaciones entre multiples personajes y etiquetas estructuradas de accion y estado para el proyecto Home: Equestria (version 0.3.3 Ponyville Overhaul). El ajuste se realizo en dos etapas: primero un SFT QLoRA (v6) y despues un DPO QLoRA (v7), ambos con el modo de razonamiento desactivado (`enable_thinking=False`) para reducir la latencia en inferencia local.

El modelo base es un transformer MoE de 25.233.142.046 parametros totales (aproximadamente 26B), con 128 expertos segun la model card. La cuantizacion publicada es una mezcla de precisiones (`iIQ4_XS_Q8attn`) generada con una matriz de importancia especifica del dominio: proyecciones de atencion en `Q8_0`, expertos MoE en `IQ4_XS` e `IQ4_NL`, proyecciones densas FFN en `Q8_0`, embeddings en `Q6_K` y normas, routers y escalas en `F32`. El repositorio ocupa 14.8 GB y contiene unicamente los pesos del modelo de lenguaje, sin proyector de vision.

Su relevancia actual radica en que demuestra un flujo completo de especializacion de un MoE grande para inferencia local de baja latencia: cuantizacion con imatrix de dominio, preservacion de la compatibilidad con el cabezal de decodificacion especulativa MTP del modelo base y tecnicas opcionales de steering (vectores de control con ReLU y penalizacion DRY) para reducir frases cliche en el dialogo generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (128 expertos, segun la model card) |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | 4B (deducido de la nomenclatura A4B; no se detalla en la model card) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en `llama-server`; no se indica el maximo del modelo base) |
| Tipos de cuantizacion | imatrix `IQ4_XS` + `Q8_0` en atencion (`iIQ4_XS_Q8attn`); expertos MoE en `IQ4_XS`/`IQ4_NL`, FFN denso y atencion en `Q8_0`, embeddings en `Q6_K`, normas/routers/escalas en `F32` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 14.786.295.360 bytes, 13.77 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (MoE) de 128 expertos y aproximadamente 25.2B parametros totales, de los cuales se activan unos 4B por token segun la nomenclatura A4B. El ajuste fino se realizo en dos fases: una primera fase de SFT con QLoRA (version v6) y una segunda fase de DPO con QLoRA (version v7), ambas con el modo de razonamiento desactivado para alinearse con `llama-server --reasoning off`. El router MoE se mantuvo congelado durante el DPO, lo que preserva la compatibilidad con el cabezal de borrador MTP del modelo base (`mtp-gemma-4-26B-A4B-it.gguf`) para decodificacion especulativa.

La cuantizacion se genero a partir de los pesos fusionados en BF16 de la v7-DPO usando una matriz de importancia especifica del dominio (`equestria-v4.imatrix.gguf`, con 120 fragmentos de calibracion y 295 entradas). La mezcla de precisiones busca conservar la precision de instrucciones y etiquetas mientras mantiene compacto el MoE de 128 expertos. Ademas, el autor publica un paquete opcional de steering (`equestria-v7-steering.zip`) con un vector de control unitario y una tabla de umbrales por capa: en las capas 12 a 24, `relu_proj` resta el 35% de la componente que supera cada umbral, y la penalizacion DRY desincentiva secuencias de tokens repetidas. Ninguna de estas tecnicas modifica los pesos guardados.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogo de personajes en tiempo real y conversaciones entre multiples personajes.
- Generacion de etiquetas estructuradas de accion y estado para el motor del juego Home: Equestria (0.3.3 Ponyville Overhaul).
- Razonamiento desactivado por diseno (`enable_thinking=False`), priorizando baja latencia sobre cadenas de pensamiento extensas.
- Compatibilidad con decodificacion especulativa mediante el cabezal MTP del modelo base (`--spec-type draft-mtp`).
- Soporte opcional de steering en inferencia con vectores de control (ReLU) y penalizacion DRY en una build parcheada de `llama.cpp`.
- Capacidades del modelo base (codigo, matematicas, tool calling, agentes) no documentadas en la model card de este ajuste; no se confirma su preservacion tras el SFT/DPO.
- Capacidad de vision no incluida: el GGUF contiene solo los pesos del modelo de lenguaje, sin archivo `mmproj`.

## Casos de uso

- Dialogo de personajes en tiempo real en Home: Equestria: el modelo genera respuestas de personaje con etiquetas de accion y estado consumidas por el motor del juego, con latencia reducida gracias al modo de razonamiento desactivado y a la cuantizacion IQ4_XS.
- Conversaciones entre multiples personajes: el ajuste SFT/DPO esta entrenado para alternar intervenciones de varios personajes con formato estructurado, lo que permite gestionar escenas con varios interlocutores en una misma ventana de 16.384 tokens.
- Inferencia local en equipos de consumo: el archivo GGUF de 13.77 GiB cabe en GPUs con 16 GB o mas de VRAM y se ejecuta con `llama-server` de `llama.cpp` sin necesidad de infraestructura en la nube.
- Servidor de dialogo con API compatible con OpenAI: el despliegue con `llama-server` expone un endpoint local (`--host 127.0.0.1 --port 18791`) que clientes del juego o herramientas externas pueden consumir con parametros de muestreo fijos (`temp 0.6`, `top-k 64`, `top-p 0.9`, `min-p 0.05`, `repeat-penalty 1.1`).
- Reduccion de frases cliche en produccion: el paquete de steering con ReLU en capas 12-24 y penalizacion DRY permite disminuir repeticiones y formulas manidas sin reentrenar el modelo, segun la comparativa offline incluida en la model card.
- Aceleracion mediante decodificacion especulativa: al conservar la compatibilidad con el cabezal MTP del modelo base, el modelo alcanza una mediana de 154,5 tokens por segundo en la suite de cumplimiento de 60 casos, adecuado para escenas con muchos turnos.
- Evaluacion de tecnicas de cuantizacion de dominio: el repositorio sirve como referencia reproducible de cuantizacion mixta con imatrix especifica de dominio sobre un MoE de 128 expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta una medida de rendimiento de decodificacion especulativa con el cabezal MTP:

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput con MTP speculative decoding | 154,5 tok/s (mediana) | Suite de cumplimiento de 60 casos, `--spec-draft-n-max 3` |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-15 GB para cargar el archivo GGUF completo de 13.77 GiB con `--n-gpu-layers 99`, mas el espacio de la cache KV para el contexto configurado (16.384 tokens).
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090 en consumo; A100 o H100 en servidor). La model card no especifica un modelo concreto probado, aunque menciona una build CUDA para las pruebas de generacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM; no cabe en GPUs de 8-12 GB sin descargar capas a CPU.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` (metodo documentado), con soporte de `--reasoning off`, vectores de control y DRY en una build parcheada, y decodificacion especulativa MTP con `--model-draft`. No se documentan otros motores (vLLM, Ollama, TGI).
- Latencia y throughput estimados: mediana de 154,5 tok/s con decodificacion especulativa MTP en la suite de 60 casos; sin datos de throughput sin MTP.
- Descarga: `hf download ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF gemma-4-26B-A4B-it-equestria-v7-dpo.iIQ4_XS_Q8attn.gguf`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo se puede situar frente a:

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gemma-4-26B-A4B-it-equestria-v7-dpo (este) | 25,2B (MoE, ~4B activos) | 16.384 tokens (configuracion recomendada) | Apache 2.0 | Ajuste fino para Home: Equestria, solo ingles, GGUF IQ4_XS |
| google/gemma-4-26B-A4B-it | 25,2B (MoE, ~4B activos) | no disponible | Apache 2.0 | Modelo base generalista; incluye capacidades de vision que este GGUF no conserva |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgos en la model card; al ser un ajuste fino sobre un dominio muy concreto (Home: Equestria), el comportamiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el ajuste DPO esta orientado a estilo conversacional, no a precision factual.
- Limitaciones de contexto e idioma: solo se declara ingles (`en`); la longitud de contexto recomendada es de 16.384 tokens y no se indica el maximo del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento del ajuste pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Sin vision: el GGUF no incluye proyector multimodal (`mmproj`), por lo que no puede procesar imagenes aunque el modelo base si pueda.
- Razonamiento desactivado: el modelo fue entrenado con `enable_thinking=False`; activar el modo de razonamiento puede degradar la calidad de las respuestas.
- Dependencia de una build parcheada de `llama.cpp` para las funciones opcionales de steering (ReLU y DRY); la build fijada emite un aviso de argumento duplicado para los separadores de secuencia DRY.
- El paquete de steering y el cabezal MTP son descargas adicionales no incluidas en el archivo GGUF principal.
- El modelo esta especializado en un unico videojuego y comunidad; su uso como asistente general no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Proyecto Home: Equestria: https://github.com/homedevanon/home-equestria
- Repositorio Local Dialogue: https://github.com/ponywizard/local-dialogue
- Ultima release de Local Dialogue: https://github.com/ponywizard/local-dialogue/releases/latest
- Build parcheada de llama.cpp (cvec-relu): https://github.com/ponywizard/llama.cpp/releases/tag/cvec-relu-v1.0
- Paquete de steering v7: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF/resolve/main/equestria-v7-steering.zip
