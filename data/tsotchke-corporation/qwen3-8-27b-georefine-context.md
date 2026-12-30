# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context

## Resumen

Selenite-Qwen3.8-27B-Clear (publicado en Hugging Face como `Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context`) es un paquete de compresion sin perdidas del modelo multimodal `Qwen/Qwen3.8-27B`, desarrollado por Tsotchke Corporation mediante su codec GeoRefine `BCTX v2`. No es un modelo nuevo ni un modelo cuantizado en sentido estricto: el paquete comprime los 18 shards de safetensors y 13 activos del checkpoint original de 55,586 GB a 36,314 GB (factor 1,530696x) y los restaura bit a bit, con cero cambios de bit y sin cuantizacion, poda ni ablacion.

El modelo subyacente es Qwen3.8-27B, con 27.781.427.952 parametros, arquitectura `qwen3_5` de tipo transformer, pipeline `image-text-to-text` (vision-lenguaje) y capacidad de generacion de texto, razonamiento, codigo y uso agentico. La gran ventaja practica del paquete es reducir el espacio en disco y el ancho de banda de descarga en un 34,7 % manteniendo exactitud numerica completa: tras restaurar a BF16 se obtiene un checkpoint estandar compatible con vLLM, SGLang, Transformers, MLX y llama.cpp.

Es relevante ahora porque propone un enfoque de "compresion de checkpoint" alternativo a la cuantizacion (GGUF Q4/Q8, AWQ, GPTQ), evitando la perdida de calidad y las validaciones de regresion que exige cualquier esquema con perdidas. La contrapartida es la dependencia de un runtime propietario (`georefine-runtime>=3.9.0`) en Linux x86-64 con CUDA para servir directamente el formato comprimido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`qwen3_5`, vision-lenguaje, pipeline `image-text-to-text`) |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica: el paquete es compresion sin perdidas bit-exacta; restaura BF16/bfloat16 |
| Idiomas soportados | Ingles, chino y multilingue (segun etiquetas `en`, `zh`, `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario `BCTX`/`PPCX` (36,314 GB) que restaura a safetensors BF16 (18 shards, 55,586 GB) |
| Modelo base | `Qwen/Qwen3.8-27B` (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) |
| Tamano del repositorio | 46,3 GB |
| Runtime requerido | `georefine-runtime>=3.9.0` o `georefine-context-fast-runtime==0.1.1+cu129` |
| Plataforma verificada | Linux x86-64 con CUDA; Windows y macOS Metal no cualificados en esta release |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de 27.781.427.952 parametros que procesa texto e imagen (pipeline `image-text-to-text`) y esta orientado a generacion de texto, razonamiento, programacion, conversacion y flujos agenticos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion tecnica del paquete no esta en la arquitectura neuronal, sino en el codec GeoRefine `BCTX v2`, que aplica compresion sin perdidas con verificacion criptografica: el manifest del paquete tiene un SHA-256 fijado (`bbac23fdeba3020f8951d7a0a005016985c40add08979f37a85df2f22ccbacee`) y la restauracion reproduce los 18 shards y los 13 activos del checkpoint original bit a bit (0 bit flips). El paquete incluye un runtime de servidor (`glc_serve.context_batch_server`) con perfil `BCTX`/`TBE21-v2` medido en Linux CUDA, y ofrece una ruta de "zero lock-in": decodificar el paquete a BF16 y servir con vLLM estandar (`vllm serve ./qwen38-restored-bf16 --dtype bfloat16`). No se admite `from_pretrained` directamente sobre los frames `BCTX`/`PPCX`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y conocimiento general (evaluado en ARC-Challenge y MMLU).
- Razonamiento matematico de varios pasos (evaluado en GSM8K).
- Generacion de codigo (evaluado en HumanEval con ejecucion real).
- Comprension de imagen y texto (vision-lenguaje): etiquetas `vision`, `vision-language`, `multimodal`.
- Flujos agenticos y de varios pasos (`agentic`), la model card menciona soporte agentico aunque no detalla tool calling ni function calling de forma explicita.
- Capacidad multilingue con foco en ingles y chino.
- Modo de razonamiento (`reasoning` en las etiquetas; la model card no detalla etiquetas think).
- Despliegue estandar tras restauracion: vLLM, SGLang, Transformers, MLX y llama.cpp.

## Casos de uso

- Atencion al cliente automatizada: el modelo es conversacional y multilingue; tras restaurar a BF16 se puede servir con vLLM y gestionar dialogos de varios turnos con la ventana de contexto del modelo base (no publicada). La compresion reduce el almacenamiento en 19,27 GB por instancia desplegada.
- Generacion de codigo en produccion: con 87,5 % de pass@1 declarado en HumanEval (N=40), es adecuado para asistentes de autocompletado, generacion de tests y revisiones; puede integrarse en pipelines de CI/CD como servicio OpenAI-compatible con vLLM.
- Razonamiento matematico asistido: con 96,88 % de exact match en GSM8K (N=64, greedy, 1024 tokens) es viable para tutoria, resolucion de problemas aritmeticos y verificacion de calculos en herramientas internas.
- Analisis de documentos con imagenes: al ser un modelo `image-text-to-text` puede extraer informacion de capturas, formularios o diagramas e integrarla en flujos de extraccion estructurada.
- Agentes de investigacion y automatizacion: las etiquetas `agentic`, `reasoning` y `coding` lo orientan a tareas de varios pasos como navegacion asistida, resumen de fuentes y generacion de scripts.
- Almacenamiento y distribucion de checkpoints en entornos con restricciones de ancho de banda: el paquete pasa de 55,586 GB a 36,314 GB con restauracion bit-exacta, lo que abarata el espejado interno del checkpoint entre clústeres y el archivo a largo plazo sin perder exactitud BF16.
- Reproducibilidad de evaluaciones: al ser bit-exacto, permite reejecutar benchmarks del modelo base sin deriva numerica introducida por cuantizacion, algo util en auditorias de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Resultado |
|---|---|---|---|
| Razonamiento y conocimiento | AI2 ARC-Challenge (test, N=200) | Accuracy | 97,0 |
| Conocimiento del mundo | MMLU (test, N=200 estratificado) | Accuracy | 82,5 |
| Razonamiento matematico | GSM8K (test, N=64, greedy, 1024 tokens) | Exact Match | 96,88 |
| Generacion de codigo | HumanEval (test, N=40, ejecucion real) | pass@1 | 87,5 |

No se han publicado en la informacion disponible resultados de benchmarks de otros modelos comparables ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia estructural, un checkpoint BF16 de 27.781.427.952 parametros ocupa aproximadamente 55,6 GB en pesos, por lo que la inferencia completa requiere GPU de alta capacidad; no hay datos publicados de consumo con cuantizacion.
- GPU verificadas por el autor: NVIDIA RTX PRO 6000 Blackwell (96 GB, CUDA 12.9, Linux) y NVIDIA A100-SXM4-40GB (worker residente).
- GPU de consumo: no cualificadas en esta release; Windows y macOS Metal no estan soportados para servir directamente el paquete comprimido.
- Almacenamiento: 36,314 GB para el paquete comprimido mas 55,586 GB si se restaura a safetensors densos BF16 (conviene reservar espacio para ambos).
- Opciones de despliegue: `georefine-runtime>=3.9.0` o `georefine-context-fast-runtime==0.1.1+cu129` con `glc_serve.context_batch_server` para servir sobre frames `BCTX`/`PPCX`; o restauracion a BF16 y despliegue con vLLM, SGLang, Transformers, MLX o llama.cpp. `from_pretrained` directo no esta soportado sobre el paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Clear | 27,78 B | No disponible | Apache 2.0 | Paquete `BCTX`/`PPCX` 36,31 GB que restaura a safetensors BF16 55,59 GB | Hugging Face, runtime Linux CUDA propio |
| `Qwen/Qwen3.8-27B` (modelo base) | 27,78 B | No disponible | Apache 2.0 | Safetensors BF16 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con el modelo base: mismas capacidades y resultados numericos, con 1,530696x menos almacenamiento, a cambio de requerir un paso de restauracion y un runtime especifico. No se proporcionan datos de otros modelos de tamano similar para comparar.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor, con muestras pequenas (N=40 en HumanEval, N=64 en GSM8K, N=200 en ARC-Challenge y MMLU) y no verificados de forma independiente; deben tomarse como orientativos.
- El paquete no se puede cargar directamente con `from_pretrained` sobre los frames `BCTX`/`PPCX`: hay que restaurar a BF16 o usar el runtime Linux CUDA emparejado.
- El runtime directo solo esta cualificado en Linux x86-64 con CUDA; Windows y macOS Metal quedan fuera de esta release.
- Requiere `georefine-runtime>=3.9.0`, una dependencia externa al ecosistema Transformers estandar, lo que introduce un punto adicional de mantenimiento y de cadena de suministro.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar el comportamiento del modelo base Qwen3.8-27B, arrastra los sesgos del dataset de entrenamiento de origen, no detallado.
- Riesgo de alucinacion: no hay informacion publicada sobre tasas de alucinacion con este paquete; aplican las precauciones normales de un modelo generativo de 27B.
- Idiomas: la cobertura se limita a lo indicado (ingles, chino, multilingue); no hay evaluacion especifica para castellano.
- Licencia Apache 2.0 en el paquete y en el modelo base; conviene revisar las condiciones del runtime GeoRefine, que se distribuye aparte y no tiene licencia detallada en la informacion disponible.
- El repositorio ocupa 46,3 GB y la restauracion necesita espacio adicional para el checkpoint denso; en entornos con cuotas ajustadas hay que planificar el almacenamiento.
- Aviso de nomenclatura: el identificador de Hugging Face es `Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context`, mientras que la model card se refiere al modelo como `Selenite-Qwen3.8-27B-Clear` y su ejemplo de descarga usa `Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear` con una revision `v2-linux-20261101`.

## Enlaces

- Hugging Face (repositorio actual): https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-Context
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://tsotchke.org
- Repositorio alternativo citado en la model card: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
