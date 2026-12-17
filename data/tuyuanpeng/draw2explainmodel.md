# Tuyuanpeng/Draw2ExplainModel

## Resumen

Draw2ExplainModel es un adaptador LoRA de rango 32 entrenado sobre el modelo de difusion Sana-1.6B (Efficient-Large-Model/Sana_1600M_1024px_diffusers) para la generacion de ilustraciones tecnicas de tipo cutaway (vistas seccionadas de maquinaria). Lo desarrolla Yuanpeng Tu y forma parte del trabajo *Draw2Explain: Can Image Generators Explain How Machines Work?* (2026). El adaptador ensena al generador de 1.6B parametros a dibujar secciones coherentes de ingenieria, un dominio donde los modelos text-to-image genericos fallan por falta de consistencia estructural.

El problema que resuelve es la incapacidad de los generadores de imagenes actuales para producir diagramas tecnicos con coherencia estructural: piezas internas, ejes, engranajes y relaciones espaciales correctas. Segun la model card, el adaptador eleva el StructScore de Sana-1.6B en el benchmark Draw2Explain de 14.1 a 60.3 (+46.2, solo dibujo, tres semillas), lo que supone una mejora sustancial en la metrica de estructura. Es relevante para desarrolladores que necesiten generar ilustraciones tecnicas automatizadas sin entrenar un modelo desde cero.

El adaptador se distribuye en formato safetensors (formato peft) y se aplica sobre la revision `ac0da2ff55fbe434795be0dce883042e4d49e2fc` del modelo base. El repositorio ocupa 0.0 GB segun la informacion disponible, lo que es coherente con un LoRA de rango 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre proyecciones de atencion `to_q,to_k,to_v,to_out.0` de Sana-1.6B (text-to-image, diffusers) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Sana-1.6B tiene ~1.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato peft; rank, alpha y modulos objetivo en los metadatos del safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre las proyecciones de atencion (`to_q`, `to_k`, `to_v`, `to_out.0`) del modelo base Sana-1.6B en su variante diffusers de 1024 px. Se entreno durante 500 pasos sobre 2,996 placas Draw2Explain re-estilizadas. El entrenamiento se realiza con `structplan/train_sana_lora.py` del repositorio oficial.

La innovacion destacable no esta en la arquitectura del adaptador (un LoRA estandar) sino en el pipeline asociado: el adaptador ensena al generador a dibujar cutaways coherentes, y las etiquetas exactas se anaden preferentemente mediante el paso de lettering de StructPlan, incluido en el repositorio de codigo. No se dispone de informacion sobre el dataset completo, el uso de RLHF/DPO ni detalles adicionales del proceso de entrenamiento en la informacion proporcionada.

## Capacidades

- Generacion de imagenes text-to-image en el dominio de ilustracion de ingenieria (cutaway, vistas seccionadas).
- Produccion de diagramas tecnicos con coherencia estructural mejorada (StructScore de 14.1 a 60.3 en el benchmark Draw2Explain).
- Integracion con el pipeline StructPlan para anadir etiquetas exactas mediante su paso de lettering.
- Compatibilidad con la libreria diffusers y el formato peft.
- Capacidad de aplicarse como adaptador sobre el modelo base Sana-1.6B sin reentrenar el modelo completo.
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues ni modos especiales (thinking, vision, audio) en la informacion proporcionada.

## Casos de uso

- Generacion de ilustraciones tecnicas para manuales de producto: el adaptador produce vistas seccionadas de maquinaria que pueden acompanar documentacion de mantenimiento o guias de usuario, aprovechando su entrenamiento especifico en placas cutaway.
- Creacion de material didactico de ingenieria: docentes o editoriales pueden generar diagramas de mecanismos (engranajes, ejes, motores) con coherencia estructural, y anadir etiquetas con el paso de lettering de StructPlan.
- Prototipado rapido de diagramas en documentacion tecnica: equipos de ingenieria pueden generar borradores visuales de componentes internos antes de producir ilustraciones finales con CAD.
- Generacion de contenido para blogs y articulos tecnicos: el modelo permite crear imagenes explicativas de como funcionan maquinas o dispositivos, reduciendo el coste frente a ilustracion manual.
- Investigacion en generacion de imagenes estructuradas: el adaptador y el benchmark Draw2Explain sirven como linea base para evaluar coherencia estructural en generadores text-to-image.
- Automatizacion de catalogos de piezas mecanicas: combinado con prompts descriptivos, puede generar vistas seccionadas estandarizadas de componentes para fichas de producto.
- Integracion en pipelines de difusion personalizados: al ser un LoRA en formato peft sobre diffusers, puede cargarse en flujos de generacion por lotes con `gen_t2i.py` del repositorio oficial.

## Benchmarks y rendimiento

| Metrica | Sana-1.6B base | Sana-1.6B + D2E adapter | Diferencia |
|---|---|---|---|
| StructScore (Draw2Explain, solo dibujo, 3 semillas) | 14.1 | 60.3 | +46.2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo text-to-image y la model card solo reporta StructScore.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA de rango 32 sobre Sana-1.6B a 1024 px, los requisitos son los del modelo base Sana-1.6B en diffusers.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base Sana-1.6B.
- Opciones de despliegue: diffusers (libreria indicada en la model card), con el script `structplan/gen_t2i.py` del repositorio oficial. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para ilustracion tecnica o cutaway sobre generadores text-to-image).

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en ilustraciones tecnicas de tipo cutaway; su rendimiento fuera de ese dominio no esta documentado.
- Las etiquetas exactas no las genera el adaptador por si solo: la model card indica que es mejor anadirlas con el paso de lettering de StructPlan.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion visual ni limitaciones de idioma.
- La licencia MIT permite uso comercial, pero el modelo base Sana-1.6B tiene su propia licencia que debe verificarse por separado.
- El adaptador depende de una revision concreta del modelo base (`ac0da2ff55fbe434795be0dce883042e4d49e2fc`); usar otra revision puede afectar la compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion comunitaria.
- No se dispone de informacion sobre cuantizacion ni sobre requisitos de hardware especificos, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Tuyuanpeng/Draw2ExplainModel
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_1600M_1024px_diffusers
- Codigo (generacion, StructPlan, entrenamiento, evaluacion): https://github.com/yuanpengtu/Draw2Explain
- Project page: https://yuanpengtu.github.io/draw2explain/
