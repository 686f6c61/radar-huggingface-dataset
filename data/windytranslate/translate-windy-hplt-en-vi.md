# WindyTranslate/translate-windy-hplt-en-vi

## Resumen

Translate Windy HPLT EN-VI es un modelo de traduccion automatica neuronal bilingue (ingles a vietnamita) publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de un ajuste fino del modelo Marian `HPLT/translate-en-vi-v2.0-hplt_opus`, convertido al formato CTranslate2 y cuantizado a INT8 para maximizar la velocidad de inferencia en CPU.

El modelo resuelve la traduccion de texto de ingles a vietnamita en entornos donde no hay GPU disponible o donde la latencia y el coste por peticion son criticos. Su relevancia practica radica en el formato: CTranslate2 INT8 reduce el peso del repositorio a unos 0,1 GB y permite ejecutar la traduccion en hardware modesto con un consumo de memoria muy bajo.

El ajuste realizado por Windstorm Labs consistio en un LoRA de rango 8 sobre los modulos `q_proj` y `v_proj`, fusionado posteriormente en los pesos base y cuantizado a INT8. El modelo base es de arquitectura Marian, un transformer encoder-decoder especializado en traduccion, entrenado originalmente por el proyecto HPLT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Ingles (en) y vietnamita (vi), direccion en a vi |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo base es `HPLT/translate-en-vi-v2.0-hplt_opus`, una traduccion de arquitectura Marian (transformer encoder-decoder) desarrollada por el proyecto HPLT. Sobre ese modelo, Windstorm Labs aplico un ajuste fino con LoRA de rango 8 y alpha 16, con learning rate de 2,5e-06 durante 50 pasos, dirigido a los modulos `q_proj` y `v_proj`, con semilla 42. El conjunto de entrenamiento fue `opus100_en-vi` con 2.000 pares de frases. Tras el ajuste, el LoRA se fusiono en los pesos base, se modificaron 36 tensores y el resultado se convirtio a CTranslate2 y se cuantizo a INT8.

La model card incluye hashes SHA-256 tanto del `model.bin` base como del artefacto publicado, verificados despues de la cuantizacion INT8. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La longitud de contexto y el numero exacto de parametros no se indican en la informacion disponible.

## Capacidades

- Traduccion de texto de ingles a vietnamita, unico par de idiomas soportado.
- Inferencia optimizada para CPU mediante CTranslate2 en INT8.
- Modelo bilingue especializado, sin capacidades de generacion abierta, razonamiento ni codigo.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades multimodales (vision, audio).
- Decodificacion con beam search (la evaluacion usa beam 4).

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el modelo puede integrarse en scripts de procesamiento que traduzcan ficheros Markdown o cadenas de recursos del ingles al vietnamita en cada compilacion, sin depender de GPU.
- Localizacion de interfaces web y aplicaciones moviles: con 0,1 GB de peso y cuantizacion INT8, puede desplegarse en el mismo servidor de aplicaciones para traducir cadenas de UI bajo demanda con baja latencia.
- Atencion al cliente en vietnamita: traduccion de mensajes entrantes en ingles a vietnamita antes de pasarlos a un sistema de gestion de tickets, aprovechando la naturaleza bilingue del modelo.
- Traduccion de correos y notificaciones transaccionales: procesamiento por lotes de plantillas de correo en ingles hacia vietnamita en entornos de servidor sin GPU.
- Generacion de subtitulos y transcripciones: traduccion de guiones o subtitulos en ingles a vietnamita para contenido editorial, con la salvedad de que no hay evaluacion humana publicada.
- Traduccion de articulos de noticias y contenido enciclopedico: el modelo fue evaluado sobre FLORES-200, que es prosa periodistica y enciclopedica, por lo que es el dominio mas alineado con su rendimiento medido.
- Prototipado y experimentacion sin hardware especializado: investigadores que necesiten una linea base de traduccion en a vi en CPU pueden ejecutarlo en portatiles o contenedores pequenos.

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU:

| Metrica | Valor |
|---|---:|
| spBLEU | 40,35 |
| chrF | 57,7 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la informacion disponible. No se realizo evaluacion humana.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado; el modelo esta pensado para inferencia en CPU con INT8. El repositorio ocupa 0,1 GB.
- GPU recomendadas: no se especifican; al ser un modelo Marian de tamano reducido, cabria en cualquier GPU consumer, pero el artefacto publicado esta optimizado para CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1 GB de memoria, aunque no hay datos oficiales de consumo en GPU.
- Opciones de despliegue: CTranslate2 (formato nativo del artefacto); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que la evaluacion se ejecuto en CPU con INT8 y beam 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Translate Windy HPLT EN-VI | no disponible | no disponible | spBLEU 40,35 / chrF 57,7 en FLORES-200 | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-en-vi-v2.0-hplt_opus (base) | no disponible | no disponible | no disponible en la informacion | CC-BY-4.0 | Hugging Face, Marian |
| Otros modelos de traduccion en-vi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo solo traduce de ingles a vietnamita; no soporta la direccion inversa ni otros pares de idiomas.
- El ajuste fino se realizo con solo 2.000 pares de frases de `opus100_en-vi`, lo que limita la cobertura de dominios especializados.
- La evaluacion se hizo exclusivamente sobre FLORES-200 (prosa periodistica y enciclopedica) con 200 frases y sin evaluacion humana; el rendimiento en otros dominios (tecnico, juridico, coloquial) no esta medido.
- Riesgo de alucinacion y errores de traduccion en textos largos o fuera de dominio, propio de los modelos Marian sin mecanismos de verificacion.
- No se documentan sesgos conocidos ni limitaciones de contexto, pero tampoco se han publicado analisis al respecto.
- La licencia CC-BY-4.0 permite uso comercial con atribucion obligatoria; es necesario mantener la atribucion al proyecto HPLT y a Windstorm Labs como autor del ajuste.
- El modelo se distribuye unicamente en formato CTranslate2; no hay pesos en safetensors ni GGUF en la informacion disponible.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-vi
- Modelo base: https://huggingface.co/HPLT/translate-en-vi-v2.0-hplt_opus
- Catalogo de modelos de WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-en-vi
- Aplicacion web Windy Traveler: https://windytraveler.com
