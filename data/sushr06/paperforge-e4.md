# sushr06/PaperForge-E4

## Resumen

PaperForge-E4 es un adaptador LoRA (entrenado con QLoRA) sobre el modelo multimodal Qwen3-VL-4B-Instruct, publicado por el usuario sushr06. Su proposito es acotado y concreto: extraer seis campos estructurados (vendor, invoice_id, date, subtotal, tax y total) de facturas en ingles de una sola pagina, devolviendo un objeto JSON y omitiendo las claves cuyo valor no aparece o esta tapado en el documento.

El adaptador aborda un problema habitual en extraccion documental con modelos generativos: la tendencia del modelo base a inventar valores cuando un campo esta ausente o cubierto. Segun la evaluacion del autor sobre 500 paginas sinteticas con tres disenos no vistos en entrenamiento, E4 eleva el micro F1 de 0,882 a 0,941 y reduce las respuestas no soportadas del 100 % al 7 %, omitiendo 186 de 200 objetivos ocultos.

Es relevante porque demuestra que un ajuste fino muy ligero (2.949.120 parametros entrenables, rango 8) sobre un VLM de 4.000 millones de parametros puede mejorar de forma sustancial la fiabilidad de la extraccion estructurada sin tocar el codificador visual. El repositorio contiene unicamente los pesos del adaptador, no el modelo base, y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje); el adaptador solo modifica las proyecciones q_proj y v_proj del decodificador |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-VL-4B-Instruct tiene 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4-bit NF4 y computo en FP16; inferencia evaluada en FP16. No se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere descargar por separado el modelo base Qwen/Qwen3-VL-4B-Instruct |

## Arquitectura y entrenamiento

PaperForge-E4 es un adaptador LoRA de rango 8 y alpha 16 aplicado sobre las proyecciones de query y value (q_proj y v_proj) del decodificador de Qwen3-VL-4B-Instruct. El codificador visual permanece congelado durante todo el entrenamiento. El ajuste se realizo con QLoRA sobre una base cuantizada a 4 bits en formato NF4 con computo en FP16, lo que deja el numero de parametros entrenables en 2.949.120.

El conjunto de entrenamiento consta de 500 facturas sinteticas en ingles: 150 limpias, 150 degradadas, 100 con campos ausentes y 100 con campos cubiertos. Se entreno durante una epoca con 125 pasos de optimizador y semilla 43. La evaluacion se hizo con Transformers 5.24.1 y PEFT 0.22.0, usando el mismo prompt, decodificacion greedy y base en FP16 que el modelo de referencia. El prompt pide explicitamente omitir claves ausentes o cubiertas y no adivinar ni calcular valores ocultos, lo que refuerza el comportamiento de abstenerse ante informacion no visible.

## Capacidades

- Extraccion de campos estructurados de imagenes de facturas: vendor, invoice_id, date, subtotal, tax y total, devueltos como un unico objeto JSON.
- Comprension de imagen y texto (pipeline image-text-to-text) heredada del modelo base Qwen3-VL-4B-Instruct.
- Normalizacion de formato: fechas en YYYY-MM-DD y montos en USD con dos decimales y sin simbolo de moneda ni separadores de miles, segun el prompt de referencia.
- Abtencion ante campos ausentes o cubiertos: omite la clave en lugar de inventar un valor, con una tasa de omision de 186 de 200 objetivos ocultos en la evaluacion.
- Tolerancia a degradaciones visuales: mejora sobre la base en desenfoque fuerte (0,885 frente a 0,845) y baja resolucion (0,867 frente a 0,793).
- Capacidad multilingue: limitada al ingles; no se documentan otros idiomas.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion automatizada de facturas en un flujo de cuentas por pagar: el adaptador recibe la imagen de una factura de una pagina y devuelve un JSON con los seis campos, listo para volcarse a un ERP o a una base de datos contable.
- Deteccion de documentos incompletos o censurados: al omitir claves ausentes o cubiertas, el sistema puede marcar automaticamente facturas que requieren revision manual en lugar de registrar valores inventados.
- Procesamiento por lotes en GPU de gama media: con 5,98 s por pagina de mediana y 9,21 GB de memoria GPU pico en una Tesla T4, es viable procesar volumenes moderados en hardware de bajo coste.
- Digitalizacion de archivos historicos con calidad irregular: su mejora en desenfoque y baja resolucion (F1 de 0,885 y 0,867) lo hace adecuado para escaneos degradados.
- Validacion cruzada en pipelines de auditoria: el JSON extraido puede compararse contra el documento original o contra registros previos para detectar discrepancias en importes o fechas.
- Prototipado rapido de soluciones de document understanding: al ser un adaptador PEFT sobre un modelo base abierto, se puede integrar con Transformers y PEFT sin reentrenar el modelo completo.
- Base para ajuste fino adicional en dominios concretos: el adaptador sirve como punto de partida para adaptar la extraccion a otros formatos de factura o a otros idiomas.

## Benchmarks y rendimiento

Evaluacion sobre 500 paginas sinteticas (100 facturas, cinco condiciones cada una: limpia, desenfocada, reducida, campo ausente y campo cubierto), con tres disenos no vistos en entrenamiento. Mismo base FP16, mismo prompt y decodificacion greedy.

| Metrica | Base | E4 |
|---|---:|---:|
| Micro F1 en 500 paginas | 0,882 | 0,941 |
| F1 en limpio | 0,985 | 0,995 |
| F1 con desenfoque fuerte | 0,845 | 0,885 |
| F1 con baja resolucion | 0,793 | 0,867 |
| Recall de campos visibles | 0,913 | 0,944 |
| Objetivos ocultos omitidos | 0/200 | 186/200 |
| Respuestas no soportadas | 100 % | 7 % |

Rendimiento en inferencia: en una Tesla T4, E4 tardo 5,98 segundos por pagina en la mediana y 6,90 segundos en el percentil 95, con un pico de memoria GPU asignada de 9,21 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,21 GB de pico asignado en GPU con el base en FP16 y el adaptador cargado, medido en una Tesla T4.
- GPU recomendadas: Tesla T4 (validada por el autor); cualquier GPU con al menos 10-12 GB de VRAM para FP16. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en tarjetas con 12 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070 o superiores) en FP16; con cuantizacion del base a 4 bits el requisito se reduce, aunque no se aportan medidas.
- Opciones de despliegue: Transformers con PEFT y Accelerate (procedimiento documentado por el autor); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,98 s por pagina de mediana y 6,90 s en el percentil 95 en Tesla T4, con decodificacion greedy y max_new_tokens=256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperForge-E4 (adaptador sobre Qwen3-VL-4B-Instruct) | 2,95 M entrenables; base de 4.000 M | No disponible | Micro F1 0,941 en facturas sinteticas; 186/200 ocultos omitidos | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-VL-4B-Instruct (base) | 4.000 M | No disponible | Micro F1 0,882; 0/200 ocultos omitidos; 100 % respuestas no soportadas | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores de extraccion de facturas | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos es frente al modelo base, que es el mismo VLM sin el adaptador. No se dispone de informacion sobre alternativas equivalentes de extraccion documental para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Los resultados proceden de facturas sinteticas generadas con el mismo generador, fuentes, metodos de degradacion y nombres de proveedor que el entrenamiento; no establecen precision sobre facturas reales.
- La evaluacion aisla cambios de diseno, pero no cubre variabilidad real de plantillas, idiomas, monedas ni formatos de fecha distintos del ingles y USD.
- Los objetivos ocultos evaluados se limitaron a nombres de proveedor e identificadores de factura; no se comprobo el comportamiento de abtencion en el resto de campos.
- Los resultados provienen de una unica semilla de entrenamiento (43).
- Persisten errores en campos cubiertos: en 13 casos devolvio la direccion bajo un nombre de proveedor tapado y en un caso devolvio la cadena REDACTED para un invoice_id cubierto.
- Un campo visible puede contener igualmente un valor incorrecto; el autor recomienda verificar los valores extraidos contra el documento original antes de usarlos.
- El modelo solo admite ingles y facturas de una sola pagina; no se documenta soporte para documentos multipagina.
- El repositorio contiene unicamente el adaptador; es obligatorio descargar el modelo base Qwen/Qwen3-VL-4B-Instruct y respetar su licencia ademas de la Apache 2.0 del adaptador.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/sushr06/PaperForge-E4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Codigo fuente y espacio de trabajo de facturas: https://github.com/sush06/PaperForge
- Licencia: https://huggingface.co/sushr06/PaperForge-E4/blob/main/LICENSE
