# riley-perry-hq9384/tron-prescan-pl-aml-673f8a

## Resumen

`riley-perry-hq9384/tron-prescan-pl-aml-673f8a` es un repositorio de Hugging Face publicado por el usuario `riley-perry-hq9384` que, pese a estar alojado en la plataforma y etiquetado con metadatos propios de un modelo (idioma `pl`, licencia MIT, tags de blockchain), no contiene pesos de un modelo de lenguaje. El contenido de su model card describe una guia de referencia en polaco para una herramienta web de pre-scan de direcciones TRON orientada a la revision de riesgos AML sobre USDT TRC-20 y a la auditoria de allowances (`transferFrom`) de contratos TRC-20.

La pieza central del repositorio es una especificacion de lectura de un registro publico ("TRON Unified Pre-Scan Hub") que propone cuatro comprobaciones: validacion de direccion Base58 con prefijo `T`, evaluacion de riesgo AML del historial de transacciones, calculo de limites de smart contracts con permiso `transferFrom` sobre USDT y otros tokens TRC-20, y deteccion de configuraciones multi-sig inesperadas. Toda la operativa se plantea en modo solo lectura, sin acceso a claves privadas ni frases semilla.

Su relevancia es limitada desde el punto de vista de IA: no hay arquitectura, parametros, contexto ni datos de entrenamiento declarados, y el repositorio tiene 0 descargas y 0 likes. Debe tratarse como una ficha de contenido/documentacion asociada a un servicio de terceros (`troncheckhub.com`) y no como un modelo evaluable para tareas de generacion o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no declara arquitectura de modelo; el contenido es una guia de pre-scan TRON) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl (polaco, segun metadatos y model card) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se declaran pesos; no hay safetensors, GGUF ni binarios) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF, DPO o similares). El repositorio no contiene artefactos de pesos ni configuraciones de modelo (`config.json`, tokenizer, etc. no aparecen en la informacion proporcionada).

El contenido tecnicamente relevante del model card es una especificacion funcional de una herramienta de analisis on-chain con cuatro modulos: `ADDR` (validacion de checksum Base58, activacion de cuenta, saldo TRX, Energy y Bandwidth), `AML` (analisis de historial de transacciones frente a entidades sancionadas, mixers, exploits y clusters OTC de riesgo), `TRC-20` (enumeracion de contratos con permiso `transferFrom` sobre USDT y otros tokens, marcando allowances ilimitadas) y `PRE-SCAN` (revision de pesos de permisos `owner` y `active` para detectar multi-sig inesperado o control comprometido). No se describe ningun componente de aprendizaje automatico que respalde la puntuacion de riesgo AML.

## Capacidades

- Validacion de direcciones TRON en formato Base58 con prefijo `T` (34 caracteres) y comprobacion de checksum.
- Consulta de estado de cuenta: activacion en red, saldo de TRX, Energy y Bandwidth disponibles.
- Evaluacion de riesgo AML sobre historial de transacciones USDT TRC-20 frente a sanciones, mixers, exploits y clusters OTC.
- Enumeracion de allowances `transferFrom` activas de contratos TRC-20 y marcado de aprobaciones ilimitadas.
- Deteccion de configuraciones multi-sig mediante revision de pesos `owner` y `active`.
- Operacion en modo solo lectura sobre el registro publico de TRON, sin manejo de claves privadas ni frases semilla.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes multi-paso.

## Casos de uso

- Revision previa a una transferencia P2P u OTC de USDT TRC-20: el usuario introduce la direccion publica de la contraparte y obtiene una evaluacion de riesgo AML antes de aceptar fondos, con el objetivo de evitar depósitos bloqueados por exchanges u operadores de pago.
- Auditoria de allowances en DeFi: antes de interactuar con un dApp, se enumeran los contratos con permiso `transferFrom` sobre USDT y se identifican aprobaciones ilimitadas que podrian exponer los tokens si el contrato se compromete.
- Revocacion de permisos TRC-20: tras detectar allowances innecesarias o ilimitadas, el usuario firma en su propio monedero la transaccion de revocacion, ya que la herramienta solo lee el estado publico.
- Comprobacion de salud operativa de una cuenta TRON: verificacion de activacion, saldo de TRX y disponibilidad de Energy y Bandwidth para estimar si una transferencia TRC-20 requerira quemar TRX adicional.
- Deteccion de control multi-sig inesperado: revision de pesos `owner` y `active` para identificar si una cuenta ha sido modificada para exigir multiples firmas o si el control ha sido tomado por un tercero.
- Material de referencia en polaco para equipos de compliance o soporte que necesiten un checklist de pre-scan AML sobre USDT TRC-20 antes de operar con contrapartes nuevas.
- Base documental para construir un flujo interno de revision de contrapartes en un exchange o pasarela de pagos que opere con TRC-20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos de modelo que cargar).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica; el contenido es una guia y una especificacion de herramienta web.
- Opciones de despliegue: no aplica para vLLM, llama.cpp, Ollama o TGI, al no existir artefactos de modelo. El servicio referenciado se consume como aplicacion web externa (`troncheckhub.com`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje ni un modelo de analisis on-chain entrenado, por lo que no existe una categoria de comparacion clara con alternativas de parametros, contexto o rendimiento. Como referencia de categoria, las herramientas de screening AML on-chain (por ejemplo, las ofrecidas por proveedores de analitica de blockchain) operan como servicios de API o paneles web, no como modelos descargables con pesos y licencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni arquitectura de modelo: no es utilizable para inferencia, fine-tuning ni evaluacion como modelo de IA.
- La evaluacion de riesgo AML descrita no especifica metodologia, fuentes de datos ni umbrales; no hay evidencia de validacion ni metricas de precision o recall.
- El model card incluye enlaces promocionales a un dominio de terceros (`troncheckhub.com`) y no documenta quien opera el servicio, su politica de privacidad ni el tratamiento de las direcciones consultadas.
- Riesgo de dependencia de terceros: la utilidad practica depende por completo de la disponibilidad y del comportamiento del servicio externo referenciado.
- La documentacion esta integramente en polaco, lo que limita su uso por equipos no polaco-parlantes.
- El aviso del propio model card advierte de no introducir nunca frases semilla ni claves privadas; cualquier flujo que las solicite debe considerarse sospechoso.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en el mismo instante (2026-12-17T13:38:07Z / 13:38:08Z), lo que sugiere una publicacion automatizada o de bajo mantenimiento.
- La licencia MIT cubre el contenido del repositorio, pero no aclara las condiciones de uso del servicio web externo enlazado.
- No hay garantia de exactitud de las puntuaciones AML ni de la deteccion de allowances; en produccion debe complementarse con verificacion manual en el monedero y con proveedores de compliance reconocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/riley-perry-hq9384/tron-prescan-pl-aml-673f8a
- Servicio externo referenciado en el model card (version en polaco): https://troncheckhub.com/pl/?s=hf&c=aml
