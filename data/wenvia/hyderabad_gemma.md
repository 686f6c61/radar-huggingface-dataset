# Wenvia/Hyderabad_Gemma

## Resumen

Hyderabad_Gemma es un adaptador LoRA (QLoRA) sobre Gemma 3 12B Instruct, desarrollado por Wenvia, especializado en la extracción de información estructurada a partir del OCR de documentos de propiedad en telugu procedentes de Andhra Pradesh y Telangana. El modelo recibe el texto OCR de una escritura de propiedad y devuelve un único objeto JSON con las partes implicadas, los datos de la propiedad, los importes y los detalles de registro. Es la versión 3 del adaptador y hermana del modelo equivalente para kannada.

La relevancia del proyecto reside en su enfoque metodológico: la versión 3 elimina campos que no podían puntuarse de forma fiable (`pincode`, `registration_office`, `stamp_duty_fee`, `state` y el bloque de parte confirmante) y publica una evaluación separada para Andhra Pradesh y Telangana, sin promediar ambas regiones. Además, corrige el conjunto de referencia (gold set) de la versión 2 tras detectar tres errores de etiquetado, y documenta explícitamente la diferencia entre las cifras publicadas originalmente y las recalculadas.

El adaptador se distribuye como pesos PEFT en safetensors, con licencia Gemma, y está pensado para integrarse en pipelines de digitalización documental y registro de la propiedad en el sur de la India. Su ventana de contexto heredada de Gemma 3 12B es de 128 000 tokens, aunque la model card no lo confirma explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Gemma 3 12B Instruct, transformer decoder-only |
| Parametros totales | 12 000 millones (modelo base); adaptador LoRA de tamaño no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Gemma 3 12B soporta 128 000 tokens |
| Tipos de cuantizacion | modelo base en bnb-4bit (4 bits, bitsandbytes); el adaptador se distribuye en safetensors |
| Idiomas soportados | telugu (te), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base `unsloth/gemma-3-12b-it-bnb-4bit` |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre Gemma 3 12B Instruct cuantizado a 4 bits con bitsandbytes, partiendo de la versión publicada por Unsloth. Se trata de un ajuste fino supervisado orientado a una tarea de extracción de información con salida JSON estricta, no de un modelo entrenado desde cero. La model card no detalla el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO; únicamente indica que el corpus se construye a partir de OCR de escrituras de propiedad de Andhra Pradesh y Telangana.

La innovación principal es de tipo metodológico y de evaluación más que arquitectónico. La versión 3 publica 12 prompts (4 registros de instrucción por 3 porciones de esquema) verificados byte a byte contra las cadenas usadas en entrenamiento, lo que permite reproducir exactamente las condiciones de inferencia. Asimismo, el esquema de salida se reduce para alinearse con el modelo hermano de kannada y se eliminan campos cuya convención de etiquetado estaba sin resolver en el registro fuente. La evaluación se realiza con decodificación greedy sobre 16 documentos retenidos (11 de Andhra Pradesh y 5 de Telangana), puntuados por separado.

## Capacidades

- Extracción de información estructurada: convierte el OCR de una escritura de propiedad en un objeto JSON con un esquema fijo.
- Salida JSON estricta: el esquema cubre `buyer_details`, `seller_details`, `property_details` (dirección del schedule C, contraprestación de venta, tasa de registro) y `document_details` (fecha de transacción).
- Extracción de entidades: nombres, sexo, nombre del padre, número de Aadhaar, número de PAN y dirección de compradores y vendedores.
- Diferenciación de roles: distingue comprador y vendedor sin intercambios de rol en la evaluación publicada (0 swaps en 11 documentos de AP y 0 en 5 de TS).
- Manejo de documentos en telugu e inglés: responde en el alfabeto hacia el que tiende el documento (latino en AP, telugu en TS cuando no hay roster en inglés).
- Extracción de identificadores sin validación: devuelve Aadhaar y PAN tal como aparecen impresos o `null`; no calcula checksums.
- Soporte de 12 variantes de prompt que cubren distintos registros y porciones de esquema.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio.

## Casos de uso

- Digitalización de registros de propiedad en Andhra Pradesh y Telangana: el adaptador procesa el OCR de escrituras y devuelve JSON listo para ingerir en una base de datos catastral, reduciendo la transcripción manual de partes, importes y fechas.
- Automatización de due diligence inmobiliaria: un bufete o fondo puede extraer comprador, vendedor, contraprestación y tasa de registro de lotes de escrituras para detectar discrepancias antes de cerrar una operación.
- Verificación de KYC documental: la extracción de Aadhaar y PAN de compradores y vendedores permite cotejar identidades contra registros internos, aceptando que el modelo no valida los checksums y que la validación debe hacerse aguas abajo.
- Enriquecimiento de archivos históricos: instituciones que digitalizan registros antiguos pueden convertir escrituras OCR en registros estructurados y construir índices de partes y propiedades.
- Integración en pipelines de OCR + LLM: el adaptador se inserta como etapa de post-procesado tras un motor OCR, con prompts publicados byte a byte que garantizan reproducibilidad en producción.
- Extracción de importes para conciliación fiscal: la contraprestación de venta y la tasa de registro se extraen con alta exactitud en AP (11/11 en ambos campos) y en TS (5/5 y 2/3 respectivamente), útil para conciliar recibos y challans.
- Generación de datasets etiquetados: los 12 prompts y el esquema fijo permiten usar el modelo para preetiquetar corpus documentales que después se revisan manualmente.

## Benchmarks y rendimiento

Resultados publicados en la model card, con decodificación greedy sobre 16 documentos retenidos, puntuados por separado para Andhra Pradesh (n=11) y Telangana (n=5).

| Metrica | AP v2 (n=11) | AP v3 (n=11) | TS v3 (n=5) |
|---|---|---|---|
| Intercambios de rol comprador/vendedor | 0 | 0 | 0 |
| Numero de compradores exacto | 10/11 | 11/11 | 5/5 |
| Numero de vendedores exacto | 10/11 | 11/11 | 5/5 |
| Tasa de registro exacta | 10/11 | 11/11 | 2/3 |
| Contraprestacion de venta exacta | 11/11 | 11/11 | 5/5 |
| Fecha de transaccion exacta | 11/11 | 11/11 | 3/3 |
| Nombres de partes recuperados | 26/34 | 27/34 | 13/20 |
| Direccion del schedule exacta | 0/11 | 0/11 | 0/5 |
| Prompt fuera de ventana en generacion | 0/11 | 0/11 | 0/5 |
| Salida no parseable como JSON | 0/11 | 0/11 | 0/5 |

La model card aclara que las cifras de la columna v2 no coinciden con las publicadas originalmente en la tarjeta de v2 (que declaraba 11/11 en número de compradores, vendedores y tasa de registro): el gold set original contenía tres errores, corregidos tras revisar los documentos. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre Gemma 3 12B en 4 bits, se requiere cargar el modelo base cuantizado; una estimación razonable es de 8 a 10 GB de VRAM para los pesos en 4 bits, más overhead de activaciones y contexto. La model card no publica cifras concretas.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en una sola GPU consumer con el modelo base en 4 bits.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más si se usa el modelo base en 4 bits y se limita la longitud de contexto; en 8 GB es ajustado y requiere cuantización adicional u offloading.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al modelo base con la librería `peft`; para servir en producción se puede fusionar el adaptador con el modelo base y desplegar con vLLM o TGI, o usar llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wenvia/Hyderabad_Gemma (v3) | 12B (base) + LoRA | no disponible en la card | Extraccion JSON de escrituras en telugu | Gemma | Hugging Face, 36 descargas |
| anandkaman/gemma3_12b_deedexp | 12B (base) + LoRA | no disponible | Extraccion JSON de escrituras en kannada | no disponible | Hugging Face |
| Gemma 3 12B Instruct (base) | 12B | 128 000 tokens | Generacion general, multilingue | Gemma | Hugging Face, Google AI Studio |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento de alternativas equivalentes para extracción documental en telugu.

## Limitaciones y advertencias

- Tamaño de evaluación reducido: n=11 para Andhra Pradesh y n=5 para Telangana, correspondientes a los documentos más difíciles por longitud; los intervalos de confianza son amplios.
- La dirección del schedule puntúa 0/11 y 0/5 en coincidencia exacta; la model card atribuye el fallo a una granularidad sin resolver en el gold set, no a una debilidad del modelo, y señala que recupera aproximadamente 0,4 de los tokens del gold.
- Cobertura de tasas en Telangana escasa: solo 3 de 5 documentos retenidos tienen tasa en el gold, porque el OCR de algunas páginas no devuelve texto suficiente; un `null` no implica que el documento carezca de tasa.
- Un documento de Telangana con tasa impresa `0` fue respondido como `null`; el modelo debe copiar la cifra impresa aunque sea cero.
- El alfabeto de salida no está normalizado: AP produce nombres en latino y TS en telugu cuando no hay roster en inglés; es necesario normalizar aguas abajo.
- Los identificadores (Aadhaar, PAN) se extraen pero no se validan; un identificador malformado se devuelve tal cual o como `null`.
- Cambio incompatible respecto a v2: se eliminaron campos del esquema y los prompts de v2 no funcionan con v3; es obligatorio re-descargar los 12 prompts publicados.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones de uso y obligaciones de atribución; revisar antes de desplegar en producción.
- Riesgo de alucinación en campos ausentes o ilegibles del OCR; la model card no publica tasas de alucinación específicas.
- No se documentan sesgos demográficos ni lingüísticos más allá de la variación de alfabeto entre regiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wenvia/Hyderabad_Gemma
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it-bnb-4bit
- Modelo hermano para kannada: https://huggingface.co/anandkaman/gemma3_12b_deedexp
- Licencia Gemma: https://ai.google.dev/gemma/terms
