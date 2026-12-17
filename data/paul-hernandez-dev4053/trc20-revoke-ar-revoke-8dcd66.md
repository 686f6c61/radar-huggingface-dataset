# paul-hernandez-dev4053/trc20-revoke-ar-revoke-8dcd66

## Resumen

`paul-hernandez-dev4053/trc20-revoke-ar-revoke-8dcd66` es un repositorio de Hugging Face publicado por el usuario `paul-hernandez-dev4053` que, pese a su identificador y a su etiquetado como modelo, no contiene pesos de un modelo de lenguaje: la model card describe una especificación de lectura de registros públicos de la red TRON para auditar permisos (allowances) de tokens TRC-20 como USDT y realizar cribado AML de direcciones. El contenido está redactado íntegramente en árabe y se presenta como notas de verificación ("Verification Notes") de solo lectura, con enlaces a un sitio externo de comprobación.

No se declara arquitectura, número de parámetros, longitud de contexto ni formato de pesos en la información disponible, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Su relevancia es, por tanto, documental y de nicho: sirve como material de referencia en árabe sobre riesgos de aprobaciones ilimitadas de TRC-20 y sobre comprobaciones previas a transferencias, no como un modelo evaluable para tareas de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (ar) |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO. La model card no describe ningún tipo de red neuronal ni proceso de entrenamiento; se limita a listar criterios de verificación de direcciones TRON, recursos de red (Energy, Bandwidth, TRX), puntuaciones de riesgo AML y permisos de gasto de contratos TRC-20.

Los únicos elementos técnicos descritos son reglas operativas de validación: formato de dirección Base58 de 34 caracteres que empieza por la letra T, comprobación de activación de cuenta, saldo de TRX y recursos de red, análisis de exposición a entidades de alto riesgo y detección de aprobaciones ilimitadas o de cambios en permisos de firma múltiple. No hay innovaciones técnicas de inferencia (decodificación especulativa, atención lineal, mezcla de expertos, etc.) documentadas.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe: el material está redactado en árabe; no se declaran otros idiomas.
- Capacidad especial declarada: especificación de comprobación de solo lectura sobre el registro público de TRON, orientada a auditar allowances de TRC-20 (USDT) y a estimar riesgo AML de direcciones.
- No se documenta ningún modo de pensamiento ni procesamiento de audio.

## Casos de uso

- Auditoría previa de aprobaciones TRC-20: usar la especificación para revisar permisos de gasto activos concedidos a contratos inteligentes y aplicaciones descentralizadas, identificando aprobaciones ilimitadas antes de operar con USDT.
- Cribado AML en operaciones P2P u OTC: consultar la puntuación de riesgo de la contraparte antes de recibir USDT, con el objetivo de evitar fondos vinculados a entidades sancionadas o de alto riesgo que puedan provocar congelaciones al depositar en exchanges.
- Verificación de direcciones antes de transferir: comprobar que la dirección Base58 de 34 caracteres que empieza por T es válida, que la cuenta está activada y que dispone de TRX, Energy y Bandwidth suficientes para la operación.
- Revisión de configuración de firma múltiple: detectar cambios inesperados en los permisos de la cuenta que transfieran el control a terceros o exijan firmas adicionales.
- Material formativo en árabe: emplear las notas como referencia divulgativa para usuarios arabófonos sobre riesgos de aprobaciones ilimitadas y buenas prácticas de seguridad en TRON.
- Base para herramientas internas de cumplimiento: tomar la tabla de parámetros (formato de dirección, recursos de red, AML, permisos TRC-20) como esquema de partida para construir un panel de comprobaciones previas a transacciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica pesos ni artefactos ejecutables.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; no hay ficheros de modelo que servir.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se han identificado modelos comparables en la información proporcionada, y el repositorio no contiene un modelo de lenguaje evaluable.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de inferencia; no puede desplegarse como modelo.
- La model card incluye enlaces a un dominio externo (`trcrevokecheck.com`) con parámetros de seguimiento; conviene tratarlos con cautela y no introducir en ellos frases semilla ni claves privadas, tal como la propia card advierte.
- El contenido es una especificación de solo lectura sobre datos públicos de blockchain; no constituye asesoramiento financiero ni legal, según el propio descargo del autor.
- Las puntuaciones de riesgo AML son orientativas y no equivalen a un dictamen de cumplimiento normativo.
- El material está únicamente en árabe, lo que limita su uso directo en entornos en castellano.
- Licencia MIT: permite uso comercial y modificación con atribución, pero al no existir artefactos técnicos su aplicabilidad práctica es limitada.
- El repositorio presenta 0 descargas y 0 likes y fue creado y actualizado en el mismo instante, lo que sugiere un contenido sin validación por parte de la comunidad.
- No debe interpretarse el identificador del repositorio como evidencia de que exista un modelo entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/paul-hernandez-dev4053/trc20-revoke-ar-revoke-8dcd66
- Sitio externo enlazado en la model card (árabe): https://trcrevokecheck.com/ar/?s=hf&c=revoke
