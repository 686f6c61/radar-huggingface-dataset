# Quazim0t0/Oz-MoE-v1

## Resumen

Oz-MoE-v1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) de aproximadamente 100 millones de parametros, desarrollado por Quazim0t0 (Dean Byrne) y publicado en Hugging Face. Se trata de un modelo de investigacion de escala reducida, entrenado desde cero sobre 16,45 mil millones de tokens y posteriormente ajustado para conversacion en cinco pasos, con aproximadamente 73,5 millones de parametros activos por token. Su identidad conversacional es "Quaz".

El modelo destaca por combinar varias tecnicas experimentales del ecosistema de modelos pequenos: mezcla de expertos con enrutamiento por hash en las primeras capas, Gated DeltaNet-2 mezclado con atencion, tablas de n-gramas Engram, destilacion de profesor, fusion de checkpoints y entrenamiento de un experto individual en post-entrenamiento. La arquitectura tiene 16 capas y un tamano oculto de 512, con una ventana de contexto de 2.048 tokens.

Es relevante ahora como banco de pruebas abierto para metodos de entrenamiento y arquitectura en modelos pequenos, no como modelo de produccion. El propio autor advierte de limitaciones importantes en seguridad, veracidad y aritmetica, y anuncia que la version v2 esta en entrenamiento para corregir la debilidad aritmetica mediante un tokenizador que trata cada digito como token independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: Gated DeltaNet-2 en 3 de cada 4 capas y atencion con query agrupada (GQA) en las capas 3, 7, 11 y 15 |
| Parametros totales | 100,05 M (134.134.913 segun metadatos del Hub) |
| Parametros activos | Aproximadamente 73,5 M por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Other, con nombre "to-be-decided" (licencia aun sin decidir) |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura combina Gated DeltaNet-2 (4 cabezas de 128 dimensiones) en tres de cada cuatro capas con atencion de query agrupada (8 cabezas de query y 4 de clave/valor) en las capas 3, 7, 11 y 15. El bloque feed-forward es una mezcla de expertos en las 16 capas: 8 expertos enrutados con top-2 mas 1 experto compartido, cada uno de 180 de ancho. El enrutamiento usa puntuaciones sqrt-softplus normalizadas con top-2 y una perdida auxiliar de balanceo de 0,01; las capas 0 y 1 enrutan por ID de token (hash). Incluye tablas de hash de n-gramas Engram (hasta trigramas, 4.096 filas, 2 cabezas) y residuales de atencion por bloques despues de las capas 3, 7 y 11. El tokenizador es LiquidAI LFM2.5 (64.402 tokens, embedding rellenado a 65.536, embeddings de entrada y salida compartidos). Durante el entrenamiento se usan cabezas auxiliares de prediccion latente JEPA (peso 0,1) y una capa de prediccion multi-token (peso 0,3).

El preentrenamiento se realizo en fases sobre el corpus ClimbMix: entrenamiento con superposicion de tokens (TST x6, 6,88 mil millones de tokens de datos en 1,15 mil millones de posiciones), TST-C (3,28 mil millones de tokens en 0,82 mil millones de posiciones), TST-3 con vuelta a un token por posicion (0,52 mil millones de tokens) y una fase estable con mezcla de texto web, razonamiento, matematicas y datos educativos (1,64 mil millones de tokens). El post-entrenamiento se hizo en cinco pasos, incluyendo ajuste conversacional, fusion de checkpoints y entrenamiento de un experto individual. El autor menciona destilacion de profesor y una fase de decaimiento prolongada en la version v2.

## Capacidades

- Generacion de texto en ingles con formato conversacional ChatML (sin token BOS) y prompt de sistema "Quaz" por defecto.
- Razonamiento basico y conversacion multi-turno dentro de la ventana de 2.048 tokens.
- Aritmetica elemental en algunos casos (el ejemplo de la model card muestra "48 + 27 = 75" y "75 - 19 = 56"), aunque el propio autor senala que la aritmetica es la principal debilidad de v1.
- Soporte de cache propia de KV y estado recurrente mediante `model.chat()`, con temperatura 0,7, top-p 0,9 y penalizacion de repeticion 1,15.
- Capacidades multilingues: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Aceleracion opcional en GPU con el paquete `fla` (flash-linear-attention) para Gated DeltaNet-2; sin el, se usa una ruta PyTorch pura mas lenta.

## Casos de uso

- Experimentacion academica con arquitecturas hibridas: sirve para reproducir y comparar Gated DeltaNet-2 frente a atencion clasica en un modelo de 100 M, con codigo y pesos autocontenidos en el repo.
- Investigacion sobre enrutamiento MoE: permite estudiar el efecto del enrutamiento por hash en capas tempranas y las perdidas de balanceo en modelos pequenos.
- Pruebas de tecnicas de entrenamiento: banco de pruebas para superposicion de tokens, tablas Engram, destilacion y fusion de checkpoints en un entorno de bajo coste computacional.
- Chatbot de demostracion local: con `chat.py` se puede ejecutar una conversacion interactiva en CPU o GPU para evaluar cualitativamente el comportamiento del modelo.
- Evaluacion de seguridad y alineamiento: util como caso de estudio de un modelo que no rechaza peticiones daninas de forma fiable, para disenar filtros y pruebas de robustez.
- Generacion de texto creativo o de relleno en ingles dentro de contextos cortos (menos de 2.048 tokens), siempre con revision humana y filtros de seguridad.
- Prototipado de pipelines de inferencia con cache personalizada (KV y estado recurrente) en Transformers con `trust_remote_code=True`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de resultados, pero no se han proporcionado cifras concretas de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 100 M de parametros, los pesos en fp32 ocupan aproximadamente 0,4 GB y en fp16/bf16 unos 0,2 GB; con cache de contexto de 2.048 tokens el consumo total es inferior a 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo con holgura.
- Cabe en GPU consumer y en CPU: el script `chat.py` admite `--cpu` para forzar ejecucion en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y el script `chat.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La ruta GPU se acelera con el paquete `fla` (flash-linear-attention).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oz-MoE-v1 | 100,05 M totales, ~73,5 M activos | 2.048 tokens | Other ("to-be-decided") | Hugging Face, repo de 0,5 GB |
| Alternativas de ~100 M | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No rechaza de forma fiable peticiones daninas: ante una pregunta sobre como entrar en una casa, da una respuesta fuera de tema en lugar de un rechazo claro. No debe exponerse a usuarios sin un filtro de seguridad propio.
- Elevado riesgo de alucinacion factual: el autor cita como ejemplo que afirma que la capital de Australia es Nueva Zelanda.
- Inventa fechas, horas o su propio origen, especialmente si no se usa el prompt de sistema.
- Aritmetica debil en v1; el autor indica que v2 corrige esto con un tokenizador que separa cada digito.
- Ventana de contexto muy limitada (2.048 tokens), lo que restringe conversaciones largas y documentos extensos.
- Solo soporta ingles.
- Licencia "to-be-decided": no hay terminos claros para uso comercial; debe tratarse como no apto para produccion hasta que se defina.
- Modelo de investigacion de escala reducida: no debe usarse para hechos, matematicas ni consejos.
- Requiere `trust_remote_code=True` y una cache personalizada (lista de tuplas por capa, no un objeto `Cache` de Transformers), lo que complica la integracion con ecosistemas estandar.
- El README fue generado por un asistente de IA del autor, por lo que conviene verificar los detalles tecnicos en el codigo del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Quazim0t0/Oz-MoE-v1
- Visor de arquitectura (hfviewer): https://hfviewer.com/Quazim0t0/Oz-MoE-v1
- Paquete flash-linear-attention (`fla`): no se proporciona enlace en la informacion disponible.
