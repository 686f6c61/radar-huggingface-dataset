# tphuoc13prox/aitra-reader-qwen2vl-2b-qlora

## Resumen

AiTra Reader es un adaptador LoRA (entrenado como QLoRA) sobre el modelo base Qwen/Qwen2-VL-2B-Instruct, publicado por el usuario tphuoc13prox. Su proposito es convertir la fotografia de un ticket de restaurante vietnamita en JSON estructurado con lineas de pedido (nombre, cantidad, precio unitario, importe, descuento, cargo por servicio, IVA y total). Es el primer modulo de AiTra, una aplicacion local que divide una cuenta a partir de una foto y una frase.

El adaptador tiene rango 16, alpha 32 y dropout 0,05, aplicado sobre las proyecciones de atencion y MLP del modelo de lenguaje, con el base cargado en 4 bits NF4. Se entreno durante una epoca y 1.198 pasos sobre 9.583 imagenes sinteticas de tickets. El modelo base no se incluye en el repositorio: debe descargarse por separado.

Es relevante ahora porque ilustra un caso de ajuste fino muy acotado y de bajo coste (una RTX 4050 Laptop de 6 GB) para una tarea de extraccion estructurada en un idioma y dominio concretos, con una evaluacion honesta que documenta la brecha entre datos sinteticos y fotos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen2-VL-2B-Instruct (vision-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT safetensors (adapter_model.safetensors, adapter_config.json, PEFT 0.18.1) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2-VL-2B-Instruct (revision 1860c46f12b7449d0f5b426a7474ab715342bc65), un modelo vision-lenguaje de 2.000 millones de parametros. El ajuste es un LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones de atencion y MLP del modelo de lenguaje, entrenado como QLoRA con el base cuantizado a 4 bits NF4. Se realizo una epoca y 1.198 pasos; el checkpoint final se selecciono con una regla fijada antes del entrenamiento (menor perdida media en dos conjuntos de desarrollo sinteticos).

Los datos de entrenamiento son exclusivamente sinteticos: 9.583 imagenes renderizadas de tickets. Los nombres de platos y precios proceden del repositorio vovanphuc/smartmenu (menus del Quy Nhon AI Hackathon 2022, licencia MIT), mientras que la redaccion, el diseno y el ruido tipo fotografia se generan por codigo. Los objetivos JSON se calculan tambien por codigo. No se usaron MC-OCR 2021, 5CD-AI/Viet-Receipt-VQA, 5CD-AI/Viet-Menu-gemini-VQA, ninguna foto real de ticket ni texto generado por asistentes de IA. El conjunto de entrenamiento no es publico.

## Capacidades

- Lectura de tickets impresos y detallados de comida y bebida vietnamitas a partir de una foto de movil.
- Extraccion estructurada a JSON con nombre de linea, cantidad, precio unitario, importe, descuento, cargo por servicio, IVA y total.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text).
- Especializacion en vietnamita como unico idioma declarado.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento ni audio.

## Casos de uso

- Division de cuentas en restaurantes: el adaptador lee la foto del ticket y devuelve las lineas en JSON, que la aplicacion AiTra muestra al usuario para corregir antes de repartir el importe entre comensales.
- Aplicacion local de escritorio: al ejecutarse en una GPU de consumo de 6 GB con el base en 4 bits, permite procesar tickets sin enviar imagenes a servicios en la nube, lo que reduce la exposicion de datos de comercios.
- Prototipo de digitalizacion de tickets en hosteleria vietnamita (quan, cafes, parrillas, puestos de comida), como primer paso de un flujo que despues valida y repara la salida.
- Base para investigacion en extraccion de documentos con modelos pequenos: el codigo de entrenamiento y la evaluacion permiten reproducir el ajuste con datos sinteticos propios.
- Integracion con OCR de respaldo: la aplicacion AiTra recurre a OCR cuando la salida del adaptador no supera la validacion, de modo que el modelo actua como primera etapa de un pipeline hibrido.
- Evaluacion de la brecha sintetico-real: el modelo sirve como referencia para medir cuanto cae el rendimiento al pasar de tickets renderizados a fotos reales.

## Benchmarks y rendimiento

Conjunto de prueba retenido: 51 tickets reales de comida y bebida (381 lineas), fotos de paginas web publicas, con intervalos de confianza bootstrap del 95 %.

| Metrica | Fine-tuned (este adaptador) | Base zero-shot | OCR + regex |
|---|---|---|---|
| Line-item F1 estricto (nombre, cantidad, importe) | 0,408 [0,317; 0,502] | 0,118 [0,061; 0,183] | 0,067 [0,031; 0,117] |
| Item F1 (solo cantidad e importe) | 0,672 [0,561; 0,777] | 0,382 [0,269; 0,503] | 0,519 [0,423; 0,610] |
| Coincidencia de total | 0,941 [0,863; 1,000] | 0,255 [0,137; 0,373] | 0,392 [0,255; 0,529] |
| Salida no valida como ticket | 2 de 51 | 12 de 51 | 2 de 51 |

La mejora sobre el base zero-shot en F1 estricto fue de +0,290 [+0,184; +0,394]. En dos conjuntos de desarrollo sinteticos el mismo adaptador obtuvo 0,897 y 0,844 de F1 estricto. De extremo a extremo en AiTra, 6 de 32 cuentas de prueba quedaron con todos los comensales dentro de 1.000 ₫ sin correccion humana (0,188 [0,062; 0,344]).

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB con el modelo base en 4 bits, segun el propio autor.
- GPU recomendadas: entrenado y probado en una RTX 4050 Laptop de 6 GB; cabe en GPU de consumo de 6 GB o superior.
- Latencia: 72 s por cuenta (mediana) en la RTX 4050 Laptop, incluyendo la lectura del ticket y la frase en la aplicacion AiTra.
- Despliegue: carga mediante PEFT 0.18.1 sobre el base descargado con huggingface-cli; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- El adaptador ocupa 0,1 GB en el repositorio; el modelo base se descarga aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AiTra Reader (este adaptador) | LoRA sobre base de 2B | No disponible | F1 estricto 0,408; total 0,941 | Apache-2.0 | Hugging Face |
| Qwen2-VL-2B-Instruct (base zero-shot) | 2B | No disponible | F1 estricto 0,118; total 0,255 | Apache-2.0 | Hugging Face |
| OCR + regex (pipeline clasico) | No aplica | No aplica | F1 estricto 0,067; total 0,392 | No disponible | No disponible |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con tickets renderizados: en fotos reales con reflejos, pliegues, recortes o disenos inusuales el rendimiento cae mucho (F1 estricto de 0,897 en sintetico a 0,408 en real).
- Los totales se leen con mucha mas fiabilidad que las lineas; un total correcto no implica que las lineas lo sean.
- En tickets de supermercado (codigos de articulo, disenos a dos lineas, cantidades pesadas, nombres abreviados) la salida falla a menudo la validacion.
- El conjunto de prueba es pequeno (51 tickets) y solo contiene fotos publicadas en internet, por lo que los intervalos son amplios y las fotos pueden ser mas faciles que las cotidianas.
- Fuera de alcance: tickets de comercio minorista, facturas manuscritas, facturas electronicas y capturas de pantalla, tickets no vietnamitas y cualquier uso donde un importe erroneo tenga consecuencias mas alla de dividir una comida.
- Privacidad: los tickets pueden mostrar nombre, direccion y telefono del comercio; el modelo lee el campo de comercio, por lo que se recomienda ejecutarlo en local.
- Licencia Apache-2.0, igual que el modelo base; el uso comercial esta permitido, pero el modelo base debe descargarse por separado y aceptar su propia licencia.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/tphuoc13prox/aitra-reader-qwen2vl-2b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Aplicacion AiTra: https://github.com/tphuoc13prox/AiTra
- Resultados detallados de AiTra: https://github.com/tphuoc13prox/AiTra#results
- Datos de menus de origen: https://github.com/vovanphuc/smartmenu
