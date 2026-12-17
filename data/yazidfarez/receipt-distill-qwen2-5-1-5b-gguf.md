# YazidFarez/receipt-distill-qwen2.5-1.5b-gguf

## Resumen

receipt-distill-qwen2.5-1.5b-gguf es un modelo de 1.5B parámetros derivado de Qwen2.5-1.5B-Instruct mediante destilación de conocimiento desde gpt-oss-120b, especializado en extraer información estructurada de texto OCR de recibos y devolverla como un objeto JSON válido. Lo publica YazidFarez y se distribuye en formato GGUF cuantizado a 8 bits (Q8_0, 1.65 GB), pensado para ejecutarse con llama.cpp únicamente en CPU.

Su relevancia radica en que un estudiante de 1.5B supera a su profesor de 120B en la tarea concreta: 51 % de recibos completamente correctos frente al 37 % del profesor, y un F1 a nivel de campo del 86.1 % frente al 81.2 %, sobre 100 recibos no vistos de CORD v2. El entrenamiento se hizo con LoRA (r=16, alpha=32) fusionado en los pesos base, y el modelo se acompaña de un JSON Schema para decodificación restringida que garantiza el 100 % de salidas JSON válidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1.5B (según modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración recomendada en llama-server) |
| Tipos de cuantizacion | Q8_0 (8 bits); se descartó Q4_K_M por artefactos |
| Idiomas soportados | indonesio (id), inglés (en); prompt de entrenamiento en francés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct y se afina mediante destilación de conocimiento con LoRA de rango 16 y alpha 32, que posteriormente se fusiona en los pesos base. El profesor es gpt-oss-120b, que etiqueta recibos reales del dataset CORD v2; además se emplean recibos sintéticos con respuestas conocidas por construcción. No se usaron etiquetas humanas como objetivo de entrenamiento. El entrenamiento se realizó en una GPU T4 gratuita de Kaggle y el resultado se cuantizó a Q8_0.

La innovación principal es el uso combinado de destilación y decodificación restringida: el formato de salida se aprendió con un prompt exacto en francés que debe usarse literalmente, y el JSON Schema `schema_reponse.json` fuerza la validez sintáctica de la salida. Se recomienda decodificación greedy (temperature 0, top_k 1, sin penalización de repetición).

## Capacidades

- Extracción estructurada de recibos: líneas de artículo, subtotales, impuestos, propinas, total, efectivo, cambio y método de pago.
- Generación de JSON válido contra un schema proporcionado (100 % de validez con decodificación restringida).
- Tolerancia a errores OCR: interpreta correctamente cadenas corruptas como `SubTulal` o `Lash`.
- Manejo de recibos con artículos anidados (`sous_articles`) y descuentos.
- Procesamiento de texto OCR; no lee imágenes directamente.
- Capacidad conversacional heredada del modelo base, aunque el uso previsto es la extracción en un solo turno.
- Multilingüe limitado: entrenado con textos en inglés e indonesio, con claves JSON y prompt en francés.

## Casos de uso

- Automatización de contabilidad: procesar lotes de recibos escaneados y volcar los importes extraídos a un sistema de gestión, usando el JSON Schema para validar cada salida antes de insertarla.
- Pipeline de gastos corporativos: integrar el modelo en un servicio llama-server en CPU para extraer totales y métodos de pago de tickets de empleados, con verificación humana o por reglas sobre los importes.
- Digitalización de tickets en comercio minorista: convertir el texto OCR de recibos en registros estructurados para análisis de ventas, aprovechando la tolerancia a errores OCR.
- Extracción en entornos sin GPU: desplegar en portátiles o servidores modestos gracias a que el modelo Q8_0 ocupa 1.65 GB y corre en CPU a unos 15 s por recibo en un i5-8365U de 4 núcleos.
- Generación de datos de entrenamiento: usar el modelo para etiquetar automáticamente grandes volúmenes de recibos y construir datasets de extracción estructurada.
- Validación de proveedores de OCR: comparar la salida del modelo con la de otros extractores para detectar discrepancias en totales o impuestos.
- Prototipado de investigación: servir como referencia reproducible de destilación de conocimiento con LoRA y decodificación restringida en una tarea concreta.

## Benchmarks y rendimiento

Evaluación sobre 100 recibos del split de test de CORD v2, nunca vistos en entrenamiento:

| Metrica | Qwen2.5-1.5B antes | Profesor gpt-oss-120b | Este modelo | Mismo estudiante con etiquetas humanas |
|---|---|---|---|---|
| F1 (Donut) | 49.6 % | 81.2 % | 86.1 % | 90.4 % |
| Recibos completamente correctos | 2 % | 37 % | 51 % | 59 % |
| Total correcto | 89 % | 88 % | 94 % | 94 % |
| JSON valido | 98 % | 97 % | 100 % | 98 % |

Frente al profesor: +4.9 puntos de F1 [+1.3; +8.3] y +14 recibos completamente correctos [+5; +23] con bootstrap pareado al 95 %. La diferencia solo en el total no es significativa (p = 0.11). El modelo evaluado usa el archivo Q8_0 con decodificación restringida; los demás Qwen se evaluaron sin cuantizar ni restricción, y el profesor en modo JSON.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo Q8_0 pesa 1.65 GB y cabe en RAM de cualquier portátil moderno.
- GPU recomendadas: no aplica para el uso previsto; el entrenamiento se hizo en una T4.
- Cabe en GPU de consumo (por ejemplo, RTX 4090) con holgura, aunque el caso de uso declarado es CPU.
- Despliegue: llama.cpp (`b12977`), mediante `llama-server -m receipt-distill-Q8_0.gguf -c 4096 -np 1 --port 8080`; compatible con endpoints.
- Latencia: aproximadamente 15 s por recibo en CPU Intel i5-8365U de 4 núcleos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en CORD v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| receipt-distill-qwen2.5-1.5b (Q8_0) | ~1.5B | 4096 | 86.1 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (sin afinar) | ~1.5B | 32K (modelo base) | 49.6 % | Apache 2.0 | Hugging Face |
| gpt-oss-120b (profesor) | ~120B | no disponible | 81.2 % | no disponible | Hugging Face |

El modelo destilado mejora en 36.5 puntos de F1 a su base sin afinar con un coste de inferencia muy inferior, y supera al profesor de 120B en la tarea específica a una fracción del tamaño.

## Limitaciones y advertencias

- Aproximadamente uno de cada dos recibos sigue conteniendo al menos un error en algún campo.
- El prompt de entrenamiento debe usarse literalmente; cualquier variación degrada los resultados.
- El modelo no lee imágenes: requiere texto OCR como entrada.
- La cuantización Q4_K_M se descartó porque añadía subtotales inexistentes; no se recomienda usarla.
- Idiomas limitados a inglés e indonesio en los datos; las claves JSON y el prompt están en francés.
- Uso previsto declarado como investigación y demostración, o como punto de partida en pipelines donde un humano o una regla verifique los importes.
- Riesgo de alucinación en campos ausentes del recibo, mitigado parcialmente por el schema y la instrucción de omitir claves sin información.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales relevantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YazidFarez/receipt-distill-qwen2.5-1.5b-gguf
- Código: https://github.com/yzyazid8-web/receipt-distill
- Demo en vivo: https://yzyazid8-web.github.io/recus/
- Notebook de entrenamiento: https://www.kaggle.com/code/yazidfarez/receipt-distill-entrainement
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Profesor: https://huggingface.co/openai/gpt-oss-120b
