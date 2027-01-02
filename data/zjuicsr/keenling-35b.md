# ZJUICSR/Keenling-35B

## Resumen

Keenling-35B (轻翎-35B) es un modelo vision-language de tipo Computer-Use Agent (CUA) orientado a operar interfaces graficas en tiempo real, desarrollado por el autor ZJUICSR y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un modelo "pure-vision": consume capturas de pantalla como entrada junto con texto y produce acciones sobre la interfaz, sin depender de arboles DOM ni de APIs externas, lo que lo hace aplicable tanto a aplicaciones web como a escritorio.

La arquitectura es de tipo MoE de clase 35B sobre el codigo `qwen4_moe` de la libreria `transformers`, con decodificacion especulativa MTP-3 (multi-token prediction con tres tokens) segun los datos de la model card. El modelo se publica en formato safetensors con un repositorio de 13,4 GB, lo que sugiere pesos en BF16 o una precision equivalente, e incluye soporte para las etiquetas de razonamiento "think" y un esquema de acciones propio documentado por el autor.

Su relevancia actual reside en el enfoque de latencia: la model card reporta tiempos de 150-215 ms por paso en demos de reflejos visuales jugando a juegos arcade a velocidad 1x real, y ejecuciones de tareas multi-paso en aplicaciones web complejas en 1,8-2,9 s de tiempo de modelo. Esto lo situa en la categoria de agentes de computer use con requisitos de tiempo real, frente a enfoques mas orientados a precision por encima de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en `qwen4_moe` (transformers) |
| Parametros totales | 35B (clase, segun el nombre del modelo y la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint liberado en BF16 sin cuantizar; tamanos GGUF/INT8 no publicados) |
| Idiomas soportados | ingles (en), chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Keenling-35B es un modelo multimodal de tipo Mixture-of-Experts construido sobre el tipo de modelo `qwen4_moe` de `transformers`. El pipeline declarado es `image-text-to-text`: el modelo recibe imagenes (capturas de pantalla) y texto, y emite texto estructurado que representa acciones de la interfaz. La model card lo describe como un modelo "pure-vision", es decir, la percepcion se basa exclusivamente en pixeles y no en representaciones estructuradas del arbol de accesibilidad o del DOM.

La model card menciona inferencia en BF16 sin cuantizar con MTP-3 (multi-token prediction con tres tokens), una tecnica de decodificacion especulativa que predice varios tokens por paso para reducir la latencia por token. Tambien se refiere a una taxonomia de decisiones por niveles ("Tier-1 visual reflexes", modos "Fast" y "Think", y pasos "Verify"), lo que indica que el modelo distingue entre respuestas reflejas de baja latencia y pasos de razonamiento o verificacion mas costosos. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o algun metodo de alineacion.

## Capacidades

- Percepcion visual de capturas de pantalla y salida de acciones sobre la interfaz (clics, escritura, navegacion) mediante un esquema de acciones documentado en la model card.
- Reflejos visuales de baja latencia: las demos reportan 150-215 ms por paso en tareas de apuntado y clic sobre objetivos visuales.
- Ejecucion de tareas multi-paso en aplicaciones web (demos verificadas como PASS en Figma, PayPal, Handshake y Xero), con alternancia entre pasos "Fast", "Think" y "Verify".
- Modo de razonamiento: la model card menciona etiquetas think junto con un modo "Think" diferenciado del modo rapido.
- Capacidades de agente de computer use: interaccion con interfaces graficas de escritorio y web, con esquema de acciones propio.
- Soporte multilingue limitado a ingles y chino simplificado.
- No se documenta en la informacion disponible soporte explicito de tool calling/function calling, generacion de codigo generalista, matematicas o audio.

## Casos de uso

- Automatizacion de tareas en aplicaciones SaaS: el modelo ejecuta flujos de varios pasos (buscar un proveedor y registrar un pago en un sistema de facturacion, actualizar un perfil profesional) operando la interfaz por vision, lo que permite integrarlo en herramientas RPA sin acceso a las APIs internas de cada aplicacion.
- Agentes de navegacion web: puede interpretar paginas renderizadas y decidir la siguiente accion (rellenar formularios, mover fondos, editar propiedades de diseno) usando como unica entrada la captura de pantalla, lo que evita mantener selectores DOM fragiles.
- Automatizacion de escritorio multiplataforma: al ser un modelo pure-vision, es aplicable a aplicaciones nativas y entornos donde no existe DOM, como clientes de correo, herramientas de diseno o paneles administrativos.
- Control de calidad visual y asistencia de diseno: la demo de Figma (renombrar capa y aplicar alineacion justificada) ilustra el uso para tareas de edicion guiada sobre herramientas de diseno.
- Entornos de juego y simulacion con requisitos de tiempo real: los reflejos de 150-215 ms por paso permiten prototipar agentes que actuan sobre juegos o simuladores donde la latencia percibida importa.
- Investigacion en computer use: el modelo sirve como base para estudiar el equilibrio entre razonamiento lento (modo Think) y reaccion rapida (modo Fast), y para evaluar decodificacion especulativa MTP-3 en modelos multimodales MoE.

## Benchmarks y rendimiento

Los datos de la model card corresponden a metricas de tareas de agente y demos de latencia, no a benchmarks academicos de texto puro (MMLU, HumanEval, GSM8K no aparecen en la informacion disponible).

| Metrica | Resultado Keenling-35B | Notas |
|---|---|---|
| ScreenSpot-v2 | 94,81 % | Metrica de grounding visual declarada en la model card |
| WebArena-282 | 54,26 % | Metrica de tareas web declarada en la model card |
| Aim Trainer | 200,4 ms modelo / 276,8 ms E2E; 30/30 (100 %) | Demo a 1x velocidad real, BF16 sin cuantizar, MTP-3 |
| Click Grid 16x16 | 206,3 CPM E2E / 284,2 CPM modelo; 104/104 (100 %) | Demo de 30,25 s de clics sostenidos |
| Whac-A-Mole | 150,4 ms por paso; 18/18 (100 %) | Reflejos visuales directos |
| Fruit Blitz | 214,8 ms por paso; 18/18 (100 %) | Evita bombas mientras corta objetivos |
| Figma (tipografia) | PASS en 2,9 s de tiempo de modelo | 6 pasos Fast, 2 Think |
| PayPal (transferencia de 500 USD) | PASS en 2,7 s de tiempo de modelo | 8 pasos Fast, 1 Verify |
| Handshake (perfil) | PASS en 1,8 s de tiempo de modelo | 5 pasos Fast, 1 Verify |
| Xero (facturacion) | PASS en 2,3 s de tiempo de modelo | 7 pasos Fast, 1 Verify |

No se ha publicado en la informacion disponible una comparacion directa con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 70 GB de pesos para un modelo de 35B parametros (13,4 GB de repositorio) mas memoria para el codificador visual y las cache de atencion; no se especifica el detalle exacto de los pesos activos del MoE.
- GPU recomendadas: en BF16 sin cuantizar, el modelo no cabe en una sola GPU de 80 GB junto con la cache del codificador de imagen y las cache de atencion con margen. Se recomienda A100/H100 80 GB o configuraciones multi-GPU, y H200/B200 para mayor throughput.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16. Requiere cuantizacion a 4 bits (unos 18-20 GB de pesos) para intentar caber en 24 GB, algo que no se documenta en la informacion disponible.
- Opciones de despliegue: la libreria declarada es `transformers`; la model card no documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni la existencia de pesos GGUF. Las demos se generaron en `transformers` con BF16 y MTP-3.
- Latencia y throughput: las demos reportan 150-215 ms por paso en tareas de reflejos y 1,8-2,9 s de ejecucion acumulada en tareas web de 6 a 9 pasos, en inferencia BF16 sin cuantizar con MTP-3 y a 1x velocidad real.

## Comparativa con modelos similares

No se han proporcionado datos sobre modelos comparables en la informacion disponible. Los resultados de ScreenSpot-v2 (94,81 %) y WebArena-282 (54,26 %) se publican aislados, sin tabla comparativa, por lo que no es posible establecer comparaciones cuantitativas verificadas con alternativas como Qwen-VL, UI-TARS, OS-Atlas u otros agentes de computer use. No se dispone de datos de parametros activos, longitud de contexto ni requisitos de memoria del modelo como para compararlo en igualdad de condiciones.

## Limitaciones y advertencias

- Cobertura idiomatica limitada a ingles y chino simplificado; no hay soporte declarado de castellano ni de otros idiomas.
- No se han publicado datos sobre sesgos ni sobre metodo de alineacion, por lo que el comportamiento de seguridad del modelo ante entradas adversariales (prompt injection en elementos visuales de la pantalla) es desconocido.
- Riesgo de alucinacion en la extraccion de datos de la interfaz (texto, precios, nombres de campos) al depender exclusivamente de la percepcion visual; las acciones irreversibles (pagos, borrados) requieren verificacion externa, como refleja el uso de pasos "Verify" en las demos.
- El modelo puede ejecutar acciones sobre aplicaciones reales; en produccion se recomienda un modo de sandbox y aprobacion humana para operaciones con impacto economico.
- No se documenta la longitud de contexto, lo que impide estimar el coste de mantener historial largo de capturas en tareas multi-paso.
- Los pesos se publican sin cuantizar (BF16), por lo que el despliegue en hardware de consumo no esta documentado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero no se documenta procedencia del dataset de entrenamiento ni cumplimiento de licencias de las aplicaciones de las demos (fenomenos de uso de marcas y, en particular, de nombres de productos en los ejemplos).

## Enlaces

- Hugging Face: https://huggingface.co/ZJUICSR/Keenling-35B
- README en chino simplificado: https://huggingface.co/ZJUICSR/Keenling-35B/blob/main/README_zh.md
- Derechos de las demos (URL base): https://huggingface.co/ZJUICSR/Keenling-35B/resolve/main/assets/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
