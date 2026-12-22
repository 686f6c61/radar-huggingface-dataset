# ringkubd/halal-chef-0.8b-onnx-int4

## Resumen

HalalChef-0.8B-ONNX-INT4 es un modelo de generacion de texto especializado en cocina halal, desarrollado por el usuario ringkubd a partir de una adaptacion mediante LoRA de Qwen/Qwen3.5-0.8B. Su proposito es generar recetas halal estructuradas, sustituciones de ingredientes y planes de comidas de Suhoor e Iftar en cinco idiomas (ingles, bengali, arabe, urdu e indonesio), pensado para funcionar en dispositivos Android sin conexion.

El modelo se distribuye cuantizado en INT4 y exportado al formato ONNX para ejecutarse con onnxruntime-genai (version 0.20.0), con un tamano de paquete de 536 MB y un requisito minimo de unos 3,5 GB de RAM. Es relevante porque combina un ajuste fino de dominio muy especifico (seguridad halal verificada mediante filtros lexicos) con un despliegue movil ligero, lo que permite llevar un asistente culinario multilingue a telefonos de gama media sin depender de la nube.

Con 0,8 mil millones de parametros, el modelo prioriza la eficiencia y la portabilidad sobre el rendimiento generalista. Su utilidad principal es la generacion de contenido culinario controlado y seguro en terminos de ingredientes, no la resolucion de tareas abiertas de razonamiento o programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (modo no-thinking, codificador de vision congelado) |
| Parametros totales | 0,8 mil millones (modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (CPU ONNX, int4_accuracy_level=4) |
| Idiomas soportados | en, bn, ar, ur, id |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data), con tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer pequeno con proyecciones GatedDeltaNet segun la model card. El ajuste fino se realizo mediante LoRA con r=32, lora_alpha=64 y lora_dropout=0.05, aplicado a las proyecciones de atencion de texto, MLP y GatedDeltaNet. El entrenamiento se ejecuto durante 1,0 epoca (1.648 pasos) con batch_size=32, grad_accum=1, tasa de aprendizaje 2e-4 con decaimiento coseno, 100 pasos de calentamiento y precision bf16 sobre una NVIDIA A100-SXM4-80GB.

El conjunto de datos de entrenamiento consta de 52.727 recetas de entrenamiento, 1.087 de validacion y 543 de test, todas verificadas como halal y curadas a partir de 100.000 destilaciones de Qwen/Qwen3-14B mediante un filtro lexico multilingue estricto (HalalFilter). Este filtro bloquea cerdo, manteca de cerdo, alcohol, vinos de cocina (mirin, angciu, sake) y gelatina no halal, permitiendo terminos seguros como ginger ale, beef bacon, agar-agar o alcohol-free. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto en cinco idiomas: ingles, bengali, arabe, urdu e indonesio.
- Generacion de recetas halal estructuradas con formato consistente.
- Sugerencia de sustituciones de ingredientes halal.
- Planificacion de comidas para Suhoor e Iftar.
- Conversacion multi-turno mediante plantilla de chat Qwen3.5 en modo no-thinking (etiquetas think vacias en el prompt).
- Ejecucion local en Android con onnxruntime-genai, compatible con paginas de 16 KB en arm64-v8a.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- No se documenta vision activa (el codificador de vision esta congelado).

## Casos de uso

- Aplicacion movil de cocina halal sin conexion: el modelo se integra en la app Android Halal Chef AI para generar recetas completas en el dispositivo, sin enviar datos a la nube, gracias a su empaquetado INT4 de 536 MB y su requisito de 3,5 GB de RAM.
- Generacion de recetas de Suhoor e Iftar: el modelo produce planes de comidas estructurados para Ramadhan en los cinco idiomas soportados, con ingredientes verificados como halal por el filtro de entrenamiento.
- Sustitucion de ingredientes no halal: ante una receta que incluya vino de cocina o gelatina, el modelo propone alternativas halal (por ejemplo, caldos sin alcohol o agar-agar) entrenadas con terminos permitidos explicitamente.
- Asistente culinario multilingue para comunidades de habla bengali, urdu y arabe: el modelo mantiene la coherencia de idioma (100 % en el conjunto de test) y puede atender consultas en la lengua del usuario sin traduccion intermedia.
- Verificacion previa de ingredientes en recetas: combinado con el guardia de salida HalalOutputGuard de la app, el modelo sirve como primera capa de deteccion de ingredientes prohibidos antes de mostrar la receta al usuario.
- Prototipado de asistentes de nicho en dispositivos de gama media: al ser un modelo de 0,8B en INT4, permite desplegar un asistente de dominio en telefonos con 3,5 GB de RAM y 1,2 GB de almacenamiento libre, sin GPU dedicada.
- Generacion de contenido culinario para comercios halal: el modelo puede redactar descripciones de platos y menus en varios idiomas para restaurantes o tiendas, con estructura consistente (97,97 % de completitud estructural en test).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de 543 recetas:

| Metrica | Valor |
|---|---|
| Halal Pass Rate | 100,0 % (543/543) |
| Language Match | 100,0 % (543/543) |
| Structure Completeness | 97,97 % (532/543) |
| Final Train / Eval Loss | 0,3669 / 0,3595 |
| Eval Token Accuracy | 88,8 % |
| Throughput en A100 (BF16 fusionado, vLLM 0.35.0) | 11.527,42 tok/s |

Desglose por idioma:

| Idioma | Muestras | Halal Pass | Language Match | Structure Completeness |
|---|---:|---:|---:|---:|
| Ingles (en) | 116 | 100,0 % | 100,0 % | 100,0 % (116/116) |
| Bengali (bn) | 136 | 100,0 % | 100,0 % | 97,06 % (132/136) |
| Arabe (ar) | 102 | 100,0 % | 100,0 % | 99,02 % (101/102) |
| Urdu (ur) | 136 | 100,0 % | 100,0 % | 95,59 % (130/136) |
| Indonesio (id) | 53 | 100,0 % | 100,0 % | 100,0 % (53/53) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el formato distribuido (INT4 CPU ONNX); el modelo esta pensado para ejecucion en CPU.
- RAM recomendada: 3,5 GB o mas en el dispositivo; almacenamiento libre aproximado de 1,2 GB (paquete de 536 MB mas margen).
- GPU recomendadas: no se especifican; el autor reporta 11.527,42 tok/s en una NVIDIA A100-SXM4-80GB con el modelo fusionado en BF16 y vLLM 0.35.0, pero esa configuracion es solo de referencia para evaluacion, no para el despliegue objetivo.
- Cabe en GPU de consumo: no se documenta; el objetivo es CPU movil Android arm64-v8a con paginas de 16 KB.
- Opciones de despliegue: onnxruntime-genai 0.20.0 (Python y Android); el modelo base fusionado en BF16 se evaluo con vLLM 0.35.0.
- Latencia y throughput: no se proporcionan cifras de latencia ni throughput en dispositivo movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HalalChef-0.8B-ONNX-INT4 | 0,8B | no disponible | Culinario halal, 5 idiomas, ONNX INT4 | apache-2.0 | Hugging Face (15 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Generalista multilingue | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-14B (profesor de destilacion) | 14B | no disponible | Generalista | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho muy especializado: su rendimiento fuera del dominio culinario halal no esta evaluado y previsiblemente sera inferior al de su modelo base.
- Riesgo de alucinacion en ingredientes: aunque el entrenamiento aplica un filtro lexico estricto, el modelo puede generar combinaciones o marcas no verificadas; el autor recomienda verificar etiquetas de certificacion halal locales, quesos (cuajo) y salsas.
- El filtro HalalFilter es lexico, no semantico: puede dejar pasar ingredientes no halal expresados con terminos no incluidos en el lexico o en idiomas no cubiertos.
- Cobertura linguistica limitada a cinco idiomas; no se documenta comportamiento en castellano.
- Longitud de contexto no disponible en la informacion; el ejemplo de uso fija max_length=768, lo que sugiere ventanas moderadas en produccion.
- El codificador de vision esta congelado y el modo thinking esta desactivado, por lo que no hay capacidades multimodales ni de razonamiento extendido.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que conviene revisar antes de redistribuir.
- El modelo tiene un uso muy bajo en Hugging Face (15 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la comunidad y el soporte son minimos.
- No se documentan sesgos conocidos mas alla de los derivados del corpus culinario de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ringkubd/halal-chef-0.8b-onnx-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo profesor de destilacion: https://huggingface.co/Qwen/Qwen3-14B
